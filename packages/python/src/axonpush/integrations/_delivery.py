"""How a group of queued events reaches the server.

:class:`Delivery` decides what to send, what to retry and what to give up on. It
yields :class:`Send` and :class:`Wait` steps, so the thread and the asyncio
publishers share one policy and only differ in how they perform a step.
"""

from __future__ import annotations

import random
import time
from collections import deque
from collections.abc import Callable, Generator, Iterable
from dataclasses import dataclass, field
from typing import Any

from axonpush.exceptions import AxonPushError, RateLimitError, RetryableError, ValidationError

MAX_BATCH_EVENTS = 50
# The server refuses bodies over 1 MiB; leave room for the envelope.
MAX_BATCH_BYTES = 1024 * 1024 - 1024
MAX_RETRY_DELAY_S = 60.0


@dataclass(frozen=True)
class Encoded:
    content: bytes
    environment: str | None
    time: float = field(default_factory=time.time)


@dataclass(frozen=True)
class Send:
    path: str
    content: bytes
    environment: str | None


@dataclass(frozen=True)
class Wait:
    seconds: float


Steps = Generator[Send | Wait, Any, None]


def _delay(attempt: int, error: BaseException | None) -> float:
    if isinstance(error, RateLimitError) and error.retry_after is not None:
        return min(MAX_RETRY_DELAY_S, error.retry_after)
    return min(4.0, 0.25 * 2.0**attempt) + random.random() * 0.25


def _group(events: Iterable[Encoded]) -> Iterable[list[Encoded]]:
    by_environment: dict[str | None, list[Encoded]] = {}
    for event in events:
        by_environment.setdefault(event.environment, []).append(event)
    for same in by_environment.values():
        group: list[Encoded] = []
        size = 0
        for event in same:
            length = len(event.content) + 1
            if group and (len(group) == MAX_BATCH_EVENTS or size + length > MAX_BATCH_BYTES):
                yield group
                group, size = [], 0
            group.append(event)
            size += length
        yield group


class Delivery:
    """Sends events in batches and accounts for every one of them.

    ``lost`` is called with the reason and the events given up on.
    ``stopped`` ends retries once the publisher is closed.
    """

    def __init__(
        self,
        *,
        max_retries: int,
        lost: Callable[[BaseException, list[Encoded]], None],
        stopped: Callable[[], bool],
    ) -> None:
        self._max_retries = max_retries
        self._lost = lost
        self._stopped = stopped
        self._batches = True
        self.outstanding = 0

    def deliver(self, events: list[Encoded]) -> Steps:
        self.outstanding = len(events)
        pending = deque(_group(events))
        while pending:
            group = pending.popleft()
            if len(group) > 1 and not self._batches:
                pending.extendleft([event] for event in reversed(group))
                continue
            yield from self._deliver_group(group, pending)

    def _give_up(self, error: BaseException, events: list[Encoded]) -> None:
        self.outstanding -= len(events)
        self._lost(error, events)

    def _deliver_group(self, group: list[Encoded], pending: deque[list[Encoded]]) -> Steps:
        attempt = 0
        while True:
            error: BaseException | None = None
            retry: list[Encoded] = []
            try:
                reply = yield _request(group)
            except Exception as exc:
                error = exc
                if isinstance(exc, RetryableError):
                    retry = group
                elif len(group) > 1 and _status(exc) in (400, 413, 422):
                    # One malformed event fails the whole batch; halve it to find which.
                    middle = len(group) // 2
                    pending.extendleft((group[middle:], group[:middle]))
                    return
                elif len(group) > 1 and _status(exc) in (404, 405):
                    yield from self._without_batches(group, pending)
                    return
                else:
                    self._give_up(exc, group)
                    return
            else:
                retry = self._settle(group, reply)
            if not retry:
                return
            if attempt >= self._max_retries or self._stopped():
                self._give_up(error or AxonPushError("the server could not store it"), retry)
                return
            yield Wait(_delay(attempt, error))
            attempt += 1
            group = retry

    def _settle(self, group: list[Encoded], reply: Any) -> list[Encoded]:
        """Account for each item of a batch answer and return the ones to retry."""
        results = reply.get("results") if isinstance(reply, dict) else None
        if len(group) == 1 or not isinstance(results, list):
            self.outstanding -= len(group)
            return []
        retry: list[Encoded] = []
        for position, event in enumerate(group):
            result = results[position] if position < len(results) else {"status": "retryable"}
            status = result.get("status")
            if status == "retryable":
                retry.append(event)
            elif status == "rejected":
                code = result.get("errorCode")
                self._give_up(ValidationError(f"event rejected ({code})", code=code), [event])
            else:
                self.outstanding -= 1
        return retry

    def _without_batches(self, group: list[Encoded], pending: deque[list[Encoded]]) -> Steps:
        """Tell a server without the batch route from an unknown environment, also a 404."""
        try:
            yield _request(group[:1])
        except RetryableError:
            pending.appendleft(group)
            self._batches = False
        except Exception as exc:
            self._give_up(exc, group)
        else:
            self._batches = False
            self.outstanding -= 1
            pending.appendleft(group[1:])


def _status(error: BaseException) -> int | None:
    return error.status_code if isinstance(error, AxonPushError) else None


def _request(group: list[Encoded]) -> Send:
    if len(group) == 1:
        return Send("/event", group[0].content, group[0].environment)
    content = b'{"events":[' + b",".join(event.content for event in group) + b"]}"
    return Send("/events/batch", content, group[0].environment)
