"""Background publisher utilities for axonpush integrations.

Three publisher flavours are exposed:

* :class:`BackgroundPublisher` queues events and sends them from a daemon
  thread. It accepts a sync or an async client.
* :class:`AsyncBackgroundPublisher` queues events and sends them from one
  background task on the running event loop.
* :class:`RqPublisher` is the durable Redis-backed alternative for callers who
  install ``axonpush[rq]`` and run a separate ``rq worker`` process.

All three share the ``submit() / flush() / close()`` surface that the
integration layer codes against.

Batching
--------
The first two collect up to 50 events, or whatever arrived within 200 ms, and
send them through ``POST /events/batch``. Only items the server marks
``retryable`` are sent again. Every event that does not arrive is counted in
``dropped`` and reported on the ``axonpush.publisher`` logger.

Re-entrancy guard
-----------------
Logging integrations install a sink that calls ``publisher.submit(...)``. The
publisher then issues an ``httpx`` request, and ``httpx`` itself logs through
the stdlib ``logging`` module. Without a guard the user's handler would capture
those records and re-enter ``submit()`` until the queue overflows. The
``_in_publisher_path`` context variable is set while the publisher works, and
logging integrations drop records that originate there.

Overflow
--------
Bounded queues drop on full. :class:`OverflowPolicy` picks between
``DROP_OLDEST`` (default), ``DROP_NEWEST`` and ``BLOCK``. Losses are added up and
logged once per ``DROP_WARNING_INTERVAL_S``, with the time range they cover.
"""

from __future__ import annotations

import asyncio
import atexit
import contextvars
import enum
import logging
import os
import threading
import time
import weakref
from axonpush._failures import (
    PUBLISH_FAILURE_WARN_INTERVAL_S as PUBLISH_FAILURE_WARN_INTERVAL_S,
    LossLog,
    _log_publish_failure,
    report_losses,
)
from axonpush.request_context import capture_event
from axonpush._tracing import _current_trace
from collections import deque
from datetime import datetime, timezone
from functools import wraps
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Dict,
    Iterable,
    Optional,
    Sequence,
    Union,
)

from axonpush.integrations._delivery import MAX_BATCH_EVENTS, Delivery, Encoded, Steps, Wait

if TYPE_CHECKING:
    from axonpush.client import AsyncAxonPush, AxonPush

_internal_logger = logging.getLogger("axonpush.publisher")

DEFAULT_QUEUE_SIZE = 1000
DEFAULT_SHUTDOWN_TIMEOUT_S = 2.0
DEFAULT_FLUSH_TIMEOUT_S = 5.0
BATCH_LINGER_S = 0.2
DROP_WARNING_INTERVAL_S = 10.0


_SERVERLESS_MARKERS = (
    ("AWS_LAMBDA_FUNCTION_NAME", "AWS Lambda"),
    ("FUNCTION_TARGET", "Google Cloud Functions"),
    ("AZURE_FUNCTIONS_ENVIRONMENT", "Azure Functions"),
)


_in_publisher_path: contextvars.ContextVar[bool] = contextvars.ContextVar(
    "_axonpush_in_publisher_path", default=False
)


def in_publisher_path() -> bool:
    """Return ``True`` if the current task/thread is inside a publish call.

    Logging integrations check this to short-circuit re-entry from records
    emitted by ``httpx`` / ``httpcore`` while the publisher itself is busy
    serialising a previous record.
    """
    return _in_publisher_path.get()


def detect_serverless() -> Optional[str]:
    """Return the human-readable name of the serverless host, or ``None``."""
    for env_var, name in _SERVERLESS_MARKERS:
        if os.environ.get(env_var):
            return name
    return None


class OverflowPolicy(str, enum.Enum):
    """How a bounded queue reacts when ``submit`` arrives at capacity."""

    DROP_OLDEST = "drop_oldest"
    DROP_NEWEST = "drop_newest"
    BLOCK = "block"


PublishKwargs = Dict[str, Any]


class _DropTracker:
    """Counts lost records and reports them once per interval."""

    def __init__(self, what: str, capacity: int) -> None:
        self._what = what
        self._capacity = capacity
        self._lock = threading.Lock()
        self._unlogged = 0
        self._failed = 0
        self._log = LossLog(_internal_logger, "record", DROP_WARNING_INTERVAL_S)

    @property
    def total(self) -> int:
        with self._lock:
            return self._log.total + self._failed + self._unlogged

    @property
    def failed(self) -> int:
        with self._lock:
            return self._failed

    def record_failure(self, exc: BaseException, times: Sequence[float]) -> None:
        """Count records the server refused or that ran out of retries."""
        if not times:
            return
        with self._lock:
            self._failed += len(times)
        _log_publish_failure(exc, len(times), min(times), max(times))

    def record_lost_events(self, exc: BaseException, events: list[Encoded]) -> None:
        self.record_failure(exc, [event.time for event in events])

    def record_after_close(self, with_client: bool) -> None:
        """Count a late record. Warn only if the publisher was not closed directly."""
        if with_client:
            self.record(reason="was closed with its client")
            return
        with self._lock:
            self._unlogged += 1

    def record(
        self,
        times: Optional[Sequence[float]] = None,
        *,
        at_shutdown: bool = False,
        reason: Optional[str] = None,
    ) -> None:
        """Count records from the given times, or one from now, as dropped."""
        times = [time.time()] if times is None else times
        if not times:
            return
        if at_shutdown:
            kind = "shutdown"
            text = (
                "closed with records still queued. "
                "Call flush() before exit, or close with a longer timeout"
            )
        elif reason is not None:
            kind = text = reason
        else:
            kind = "full"
            text = (
                f"queue full (capacity={self._capacity}). "
                "Increase the queue size or change the overflow policy"
            )
        self._log.add(
            kind, f"axonpush {self._what} {text}", len(times), first=min(times), last=max(times)
        )

    def report(self) -> None:
        self._log.report()


def _time_of(params: PublishKwargs) -> float:
    """When the event happened, as Unix time."""
    try:
        occurred_at = params.get("occurred_at")
        if isinstance(occurred_at, datetime):
            return occurred_at.timestamp()
        payload = params["payload"]
        return int(payload.get("timeUnixNano") or payload["startTimeUnixNano"]) / 1e9
    except Exception:
        return time.time()


def _stamp(params: PublishKwargs) -> PublishKwargs:
    """Fix the event time at submit, because delivery is delayed and batched.

    Spans and logs already carry their own time in the payload.
    """
    payload = params.get("payload")
    if params.get("occurred_at") is not None or (
        isinstance(payload, dict) and ("startTimeUnixNano" in payload or "timeUnixNano" in payload)
    ):
        return params
    return {**params, "occurred_at": datetime.now(timezone.utc)}


def _encode_all(client: Any, items: list[PublishKwargs], drops: _DropTracker) -> list[Encoded]:
    from axonpush.resources.events import encode_event

    encoded = []
    for item in items:
        try:
            encoded.append(
                Encoded(*contextvars.Context().run(encode_event, client, item), time=_time_of(item))
            )
        except Exception as exc:
            drops.record_failure(exc, [_time_of(item)])
    return encoded


def _can_batch(client: object) -> bool:
    """Custom clients that only offer ``events.publish`` are sent one event at a time."""
    return callable(getattr(type(client), "_send_events", None))


class BackgroundPublisher:
    """Thread-backed publisher.

    Accepts :class:`AxonPush` or :class:`AsyncAxonPush`. For an async client the
    worker thread sends through its own synchronous connection built from the
    same settings, so nothing depends on an event loop being alive.
    """

    def __init__(
        self,
        client: "AxonPush | AsyncAxonPush",
        *,
        queue_size: int = DEFAULT_QUEUE_SIZE,
        shutdown_timeout: float = DEFAULT_SHUTDOWN_TIMEOUT_S,
        overflow_policy: OverflowPolicy = OverflowPolicy.DROP_OLDEST,
    ) -> None:
        from axonpush.client import AsyncAxonPush, AxonPush

        self._owner = client
        self._owns_client = isinstance(client, AsyncAxonPush)
        self._client: "AxonPush" = (
            client._sync_twin() if isinstance(client, AsyncAxonPush) else client
        )
        self._queue_size = queue_size
        self._shutdown_timeout = shutdown_timeout
        self._overflow_policy = overflow_policy
        self._batching = _can_batch(self._client)
        self._batch_size = min(MAX_BATCH_EVENTS, queue_size) if queue_size > 0 else MAX_BATCH_EVENTS
        self._closed_with_client = False
        self._reset()
        _LIVE_PUBLISHERS.add(self)
        if isinstance(client, AxonPush):
            client._publishers.add(self)

    def _reset(self) -> None:
        self._drops = _DropTracker("publisher", self._queue_size)
        self._items: "deque[tuple[float, PublishKwargs]]" = deque()
        self._changed = threading.Condition()
        self._sending = 0
        self._flushing = 0
        self._closed = False
        self._finished = False
        self._delivery = (
            Delivery(
                max_retries=self._client.settings.max_retries,
                lost=self._drops.record_lost_events,
                stopped=lambda: self._finished,
            )
            if self._batching
            else None
        )
        self._thread: Optional[threading.Thread] = threading.Thread(
            target=contextvars.Context().run,
            args=(self._worker_loop,),
            name="axonpush-publisher",
            daemon=True,
        )
        self._thread.start()

    def _next_batch(self) -> list[PublishKwargs]:
        """Wait for work and return it. Empty once closed and drained."""
        with self._changed:
            self._changed.wait_for(lambda: self._items or self._closed)
            if self._batching and self._items:
                ready_at = self._items[0][0] + BATCH_LINGER_S
                self._changed.wait_for(
                    lambda: len(self._items) >= self._batch_size or self._flushing or self._closed,
                    max(0.0, ready_at - time.monotonic()),
                )
            size = self._batch_size if self._batching else 1
            batch = [self._items.popleft()[1] for _ in range(min(size, len(self._items)))]
            self._sending = len(batch)
            self._changed.notify_all()
            return batch

    def _worker_loop(self) -> None:
        _in_publisher_path.set(True)
        while batch := self._next_batch():
            try:
                if self._delivery is None:
                    self._publish_one(batch[0])
                else:
                    self._perform(
                        self._delivery.deliver(_encode_all(self._client, batch, self._drops))
                    )
            except Exception as exc:
                self._drops.record_failure(exc, [_time_of(item) for item in batch])
            finally:
                with self._changed:
                    self._sending = 0
                    self._changed.notify_all()

    def _publish_one(self, item: PublishKwargs) -> None:
        contextvars.copy_context().run(self._client.events.publish, **item)

    def _perform(self, steps: Steps) -> None:
        reply: Any = None
        error: Optional[Exception] = None
        while True:
            try:
                step = steps.throw(error) if error is not None else steps.send(reply)
            except StopIteration:
                return
            reply = error = None
            if isinstance(step, Wait):
                with self._changed:
                    self._changed.wait_for(lambda: self._finished, step.seconds)
                continue
            try:
                reply = self._client._send_events(step.path, step.content, step.environment)
            except Exception as exc:
                error = exc

    def submit(self, publish_kwargs: PublishKwargs) -> None:
        """Enqueue a publish, dropping per ``overflow_policy`` when full."""
        try:
            publish_kwargs = capture_event(self._owner, publish_kwargs)
        except Exception as exc:
            self._drops.record_failure(exc, [_time_of(publish_kwargs)])
            return
        if self._batching:
            publish_kwargs = _stamp(publish_kwargs)
        overflowed: Optional[PublishKwargs] = None
        with self._changed:
            if self._full() and not self._closed:
                if self._overflow_policy is OverflowPolicy.BLOCK:
                    self._changed.wait_for(lambda: self._closed or not self._full())
                else:
                    overflowed = publish_kwargs
                    if self._overflow_policy is OverflowPolicy.DROP_OLDEST:
                        overflowed = self._items.popleft()[1]
            if self._closed:
                self._drops.record_after_close(self._closed_with_client)
                return
            if not self._full():
                self._items.append((time.monotonic(), publish_kwargs))
                if len(self._items) == 1 or len(self._items) >= self._batch_size:
                    self._changed.notify_all()
        if overflowed is not None:
            self._drops.record([_time_of(overflowed)])

    def _full(self) -> bool:
        return 0 < self._queue_size <= len(self._items)

    @property
    def dropped(self) -> int:
        """Records that never reached the server, for any reason."""
        return self._drops.total

    @property
    def failed(self) -> int:
        """The part of ``dropped`` the server refused or that ran out of retries."""
        return self._drops.failed

    # Backwards-compat read-only attribute used by existing tests.
    @property
    def _drop_counter(self) -> int:
        return self._drops.total

    def _idle(self) -> bool:
        return not self._items and not self._sending

    def flush(self, timeout: Optional[float] = None) -> bool:
        """Send what is queued now. Waits at most ``timeout`` seconds, 5 by default.

        Returns whether everything was handled in time. Records that failed for
        good count as handled; see ``failed``.
        """
        budget = DEFAULT_FLUSH_TIMEOUT_S if timeout is None else timeout
        with self._changed:
            self._flushing += 1
            self._changed.notify_all()
            try:
                self._changed.wait_for(lambda: self._idle() or self._finished, budget)
            finally:
                self._flushing -= 1
            return self._idle()

    def close(self, timeout: Optional[float] = None) -> None:
        """Send what is queued, then stop. Idempotent.

        After ``timeout`` (the ``shutdown_timeout`` by default) the remaining
        records are discarded and counted, so exit is never held up.
        """
        if self._begin_close():
            self._finish_close(self._shutdown_timeout if timeout is None else timeout)

    def _begin_close(self) -> bool:
        with self._changed:
            if self._closed:
                return False
            self._closed = True
            self._changed.notify_all()
            return True

    def _finish_close(self, budget: float) -> None:
        deadline = time.monotonic() + budget
        with self._changed:
            self._changed.wait_for(self._idle, budget)
            abandoned = [_time_of(item) for _, item in self._items]
            unsent = self._sending
            self._items.clear()
            self._finished = True
            self._changed.notify_all()
        if abandoned:
            self._drops.record(abandoned, at_shutdown=True)
        elif unsent:
            _internal_logger.warning(
                "axonpush publisher closed while %d records were being sent; they may be lost. "
                "Call flush() before exit, or close with a longer timeout",
                unsent,
            )
        thread = self._thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=max(0.0, deadline - time.monotonic()))
            if thread.is_alive():
                return
            self._thread = None
        if self._owns_client:
            self._client.close()

    def _reset_after_fork(self) -> None:
        if not self._closed:
            self._reset()


class AsyncBackgroundPublisher:
    """Task-backed publisher for :class:`AsyncAxonPush`.

    ``submit`` is a plain method (not a coroutine) so it can be called from sync
    callbacks such as LangChain's ``on_*`` hooks. It needs a running event loop.
    Queued events survive a change of event loop.
    """

    def __init__(
        self,
        client: "AsyncAxonPush",
        *,
        max_pending: int = DEFAULT_QUEUE_SIZE,
        overflow_policy: OverflowPolicy = OverflowPolicy.DROP_OLDEST,
    ) -> None:
        from axonpush.client import AsyncAxonPush

        self._client = client
        self._max_pending = max_pending
        self._overflow_policy = overflow_policy
        self._drops = _DropTracker("async-publisher", max_pending)
        self._batching = _can_batch(client)
        self._batch_size = (
            min(MAX_BATCH_EVENTS, max_pending) if max_pending > 0 else MAX_BATCH_EVENTS
        )
        self._delivery = (
            Delivery(
                max_retries=client.settings.max_retries,
                lost=self._drops.record_lost_events,
                stopped=lambda: False,
            )
            if self._batching
            else None
        )
        self._items: "deque[tuple[float, PublishKwargs]]" = deque()
        self._sending = 0
        self._flushing = 0
        self._wake = asyncio.Event()
        self._idle = asyncio.Event()
        self._worker: Optional[asyncio.Task[None]] = None
        self._loop: Optional[asyncio.AbstractEventLoop] = None
        self._closed = False
        self._closed_with_client = False
        _LIVE_ASYNC_PUBLISHERS.add(self)
        if isinstance(client, AsyncAxonPush):
            client._publishers.add(self)

    def _ensure_worker(self) -> bool:
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            return False
        if self._loop is not loop or self._worker is None or self._worker.done():
            self._loop = loop
            self._wake = asyncio.Event()
            self._idle = asyncio.Event()
            self._sending = 0
            self._worker = contextvars.Context().run(
                loop.create_task, self._worker_loop(self._wake, self._idle)
            )
        return True

    async def _worker_loop(self, wake: asyncio.Event, idle: asyncio.Event) -> None:
        _in_publisher_path.set(True)
        while True:
            while not self._items:
                idle.set()
                wake.clear()
                await wake.wait()
            await self._linger(wake)
            size = self._batch_size if self._batching else 1
            batch = [self._items.popleft()[1] for _ in range(min(size, len(self._items)))]
            self._sending = len(batch)
            try:
                if self._delivery is None:
                    await self._publish_one(batch[0])
                else:
                    encoded = _encode_all(self._client, batch, self._drops)
                    self._sending = len(encoded)
                    await self._perform(self._delivery.deliver(encoded))
            except (asyncio.CancelledError, GeneratorExit):
                lost = len(batch) if self._delivery is None else self._delivery.outstanding
                unsent = batch[len(batch) - lost :]
                self._drops.record([_time_of(item) for item in unsent], at_shutdown=True)
                raise
            except Exception as exc:
                self._drops.record_failure(exc, [_time_of(item) for item in batch])
            finally:
                if self._wake is wake:
                    self._sending = 0

    async def _linger(self, wake: asyncio.Event) -> None:
        if not self._batching:
            return
        ready_at = self._items[0][0] + BATCH_LINGER_S
        while len(self._items) < self._batch_size and not self._flushing and not self._closed:
            remaining = ready_at - time.monotonic()
            if remaining <= 0:
                return
            wake.clear()
            try:
                await asyncio.wait_for(wake.wait(), remaining)
            except asyncio.TimeoutError:
                return

    async def _publish_one(self, item: PublishKwargs) -> None:
        token = _current_trace.set(None)
        try:
            await self._client.events.publish(**item)
        finally:
            _current_trace.reset(token)

    async def _perform(self, steps: Steps) -> None:
        reply: Any = None
        error: Optional[Exception] = None
        while True:
            try:
                step = steps.throw(error) if error is not None else steps.send(reply)
            except StopIteration:
                return
            reply = error = None
            if isinstance(step, Wait):
                await asyncio.sleep(step.seconds)
                continue
            try:
                reply = await self._client._send_events(step.path, step.content, step.environment)
            except Exception as exc:
                error = exc

    def submit(self, publish_kwargs: PublishKwargs) -> None:
        """Enqueue a publish on the running event loop, dropping per policy when full."""
        try:
            publish_kwargs = capture_event(self._client, publish_kwargs)
        except Exception as exc:
            self._drops.record_failure(exc, [_time_of(publish_kwargs)])
            return
        if self._closed:
            self._drops.record_after_close(self._closed_with_client)
            return
        if not self._ensure_worker():
            self._drops.record(reason="has no running event loop")
            return
        if 0 < self._max_pending <= len(self._items):
            # Blocking the event loop would stop the worker, so BLOCK drops the newest.
            if self._overflow_policy is not OverflowPolicy.DROP_OLDEST:
                self._drops.record([_time_of(publish_kwargs)])
                return
            self._drops.record([_time_of(self._items.popleft()[1])])
        if self._batching:
            publish_kwargs = _stamp(publish_kwargs)
        self._items.append((time.monotonic(), publish_kwargs))
        self._idle.clear()
        if len(self._items) == 1 or len(self._items) >= self._batch_size:
            self._wake.set()

    @property
    def dropped(self) -> int:
        """Records that never reached the server, for any reason."""
        return self._drops.total

    @property
    def failed(self) -> int:
        """The part of ``dropped`` the server refused or that ran out of retries."""
        return self._drops.failed

    async def flush(self, timeout: Optional[float] = None) -> bool:
        """Send what is queued now. Waits at most ``timeout`` seconds, 5 by default.

        Returns whether everything was handled in time.
        """
        if not self._items and not self._sending:
            return True
        self._ensure_worker()
        self._idle.clear()
        self._flushing += 1
        self._wake.set()
        try:
            await asyncio.wait_for(
                self._idle.wait(), DEFAULT_FLUSH_TIMEOUT_S if timeout is None else timeout
            )
            return True
        except asyncio.TimeoutError:
            return False
        finally:
            self._flushing -= 1

    async def aclose(self, timeout: Optional[float] = None) -> None:
        """Drain within one budget, then cancel and account for pending records."""
        if self._closed:
            return
        self._closed = True
        await self.flush(DEFAULT_SHUTDOWN_TIMEOUT_S if timeout is None else timeout)
        worker = self._worker
        # A task of another event loop cannot be awaited here.
        if worker is not None and not worker.done() and self._loop is asyncio.get_running_loop():
            worker.cancel()
            try:
                await worker
            except asyncio.CancelledError:
                pass
        self._worker = None
        self._discard()

    async def close(self, timeout: Optional[float] = None) -> None:
        """Alias for :meth:`aclose`."""
        await self.aclose(timeout=timeout)

    async def _close_with_client(self) -> None:
        if not self._closed:
            self._closed_with_client = True
            await self.aclose()

    def _discard(self) -> None:
        if self._items:
            times = [_time_of(item) for _, item in self._items]
            self._items.clear()
            self._drops.record(times, at_shutdown=True)


def build_publisher(
    client: Any, mode: str, queue_size: int, shutdown_timeout: float
) -> Optional[BackgroundPublisher]:
    """The publisher for a synchronous sink, or ``None`` to publish inline.

    An :class:`AsyncAxonPush` always gets one. Log records and spans often arrive
    on a thread without an event loop, where its coroutine would never run.
    """
    from axonpush.client import AsyncAxonPush
    from axonpush.integrations._utils import is_async_client

    if isinstance(client, AsyncAxonPush) or (mode == "background" and not is_async_client(client)):
        return BackgroundPublisher(client, queue_size=queue_size, shutdown_timeout=shutdown_timeout)
    return None


class RqPublisher:
    """Durable Redis-backed publisher using `python-rq <https://python-rq.org/>`_.

    Each ``submit()`` enqueues an RQ job; jobs are executed by a separate
    ``rq worker`` process so event publishing survives app restarts and is
    retried on transient failures. Requires ``pip install axonpush[rq]``.
    """

    def __init__(
        self,
        client: "AxonPush | AsyncAxonPush",
        *,
        redis_conn: Any = None,
        queue_name: str = "axonpush",
        job_timeout: str = "5m",
        result_ttl: int = 0,
        failure_ttl: int = 86400,
        retry: int = 2,
    ) -> None:
        try:
            from redis import Redis
            from rq import Queue, Retry
        except ImportError:
            raise ImportError(
                "RQ publisher requires the 'rq' extra. Install it with: pip install axonpush[rq]"
            ) from None

        # The RQ worker is a separate process, so credentials are captured as
        # plain strings here and travel with the job. Settings values are
        # unwrapped now rather than in the job: a missing key should fail at
        # construction, where the traceback points at the caller, not hours
        # later inside a worker.
        settings = client.settings
        if settings.api_key is None:
            raise ValueError(
                "RQ publisher requires an API key. Pass api_key= to the client "
                "or set AXONPUSH_API_KEY."
            )
        self._client = client
        self._api_key: str = settings.api_key.get_secret_value()
        self._tenant_id: Optional[str] = settings.tenant_id
        self._base_url: str = str(settings.base_url).rstrip("/")
        self._conn = redis_conn or Redis()
        self._queue: "Queue" = Queue(name=queue_name, connection=self._conn)
        self._job_timeout = job_timeout
        self._result_ttl = result_ttl
        self._failure_ttl = failure_ttl
        self._retry: "Retry" = Retry(max=retry)
        self._closed = False

    def submit(self, publish_kwargs: PublishKwargs) -> None:
        publish_kwargs = capture_event(self._client, publish_kwargs)
        if self._closed:
            return
        try:
            self._queue.enqueue(
                _rq_publish_job,
                self._api_key,
                self._tenant_id,
                self._base_url,
                publish_kwargs,
                job_timeout=self._job_timeout,
                result_ttl=self._result_ttl,
                failure_ttl=self._failure_ttl,
                retry=self._retry,
            )
        except Exception as exc:
            _internal_logger.warning("axonpush rq enqueue failed: %s", exc)

    def flush(self, timeout: Optional[float] = None) -> bool:  # noqa: ARG002
        """Jobs are already in Redis when ``submit`` returns, so there is nothing to wait for."""
        return True

    def close(self) -> None:
        self._closed = True


def _rq_publish_job(
    api_key: str,
    tenant_id: Optional[str],
    base_url: str,
    publish_kwargs: PublishKwargs,
) -> None:
    from axonpush.client import AxonPush

    # RQ retries a job only when it raises.
    with AxonPush(
        api_key=api_key, tenant_id=tenant_id, base_url=base_url, fail_open=False
    ) as client:
        client.events.publish(**publish_kwargs)


_LIVE_PUBLISHERS: "weakref.WeakSet[BackgroundPublisher]" = weakref.WeakSet()
_LIVE_ASYNC_PUBLISHERS: "weakref.WeakSet[AsyncBackgroundPublisher]" = weakref.WeakSet()


def close_publishers(
    publishers: "Iterable[BackgroundPublisher]", *, with_client: bool = False
) -> None:
    """Close the publishers, all sharing the longest shutdown budget among them."""
    closing = []
    for pub in list(publishers):
        if pub._begin_close():
            pub._closed_with_client = with_client
            closing.append(pub)
    deadline = time.monotonic() + max((pub._shutdown_timeout for pub in closing), default=0.0)
    for pub in closing:
        try:
            pub._finish_close(max(0.0, deadline - time.monotonic()))
        except Exception:
            pass


def _close_all_publishers() -> None:
    close_publishers(_LIVE_PUBLISHERS)
    for async_pub in list(_LIVE_ASYNC_PUBLISHERS):
        async_pub._discard()
    report_losses()


def _reset_all_publishers_after_fork() -> None:
    for pub in list(_LIVE_PUBLISHERS):
        try:
            pub._reset_after_fork()
        except Exception:
            pass


if hasattr(os, "register_at_fork"):
    os.register_at_fork(after_in_child=_reset_all_publishers_after_fork)

atexit.register(_close_all_publishers)


_FlushableT = Union[
    BackgroundPublisher,
    AsyncBackgroundPublisher,
    RqPublisher,
    Any,
]


def flush_after_invocation(
    *handlers: _FlushableT,
    timeout: Optional[float] = 5.0,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator: flush each handler after the wrapped function returns.

    Useful in serverless: wrap your Lambda handler so any queued events
    are flushed before the container is frozen.
    """

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                return fn(*args, **kwargs)
            finally:
                for h in handlers:
                    try:
                        h.flush(timeout)
                    except Exception as exc:
                        _internal_logger.warning(
                            "flush_after_invocation: %s.flush() raised: %s",
                            type(h).__name__,
                            exc,
                        )

        return wrapper

    return decorator
