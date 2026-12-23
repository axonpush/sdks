"""OTel-native telemetry for AxonPush.

Emits real OTLP over HTTP to the AxonPush ingest endpoint
(``POST {base}/v1/traces``), routed by the ``X-Axonpush-Channel`` header
and authed by ``X-API-Key`` (``X-Public-Token`` for ``pt_`` tokens). Spans follow the GenAI semantic conventions
so they are portable to any OTLP backend, not just AxonPush.

Unlike :mod:`axonpush.integrations.otel` (which converts spans to
proprietary ``app.span`` events through the events API), this module
reuses the application's own :class:`~opentelemetry.sdk.trace.TracerProvider`
and attaches a :class:`BatchSpanProcessor` that ships OTLP directly. The
``/event`` exporter stays as a fallback for callers who want channel
fan-out on the events plane.

Requires the ``otel`` extra::

    pip install axonpush[otel]

Usage::

    from axonpush.telemetry import configure_telemetry, genai_span, record_genai_response

    handle = configure_telemetry(service_name="my-agent", environment="prod")
    tracer = handle.tracer()

    with genai_span(tracer, operation="chat", request_model="gpt-4o", system="openai") as span:
        ...  # call the model
        record_genai_response(span, response_model="gpt-4o", input_tokens=12, output_tokens=48)

    handle.flush()  # serverless: call per invocation

On AWS Lambda the batch processor's ``atexit`` hook is unreliable because
the container is frozen between invocations. Detect the environment via
``AWS_LAMBDA_FUNCTION_NAME`` and call :meth:`TelemetryHandle.flush` at the
end of each invocation.
"""

from __future__ import annotations

import json
import logging as _stdlib_logging
import os
import threading
import time
from collections import deque
from contextlib import contextmanager
from typing import TYPE_CHECKING, Any, Callable, Iterator, Optional, Sequence, Tuple
from weakref import WeakKeyDictionary

try:
    from opentelemetry import trace as _trace_api
    from opentelemetry.exporter.otlp.proto.http import Compression
    from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
    from opentelemetry.sdk.resources import Resource
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import BatchSpanProcessor, SpanExporter, SpanExportResult
except ImportError:
    raise ImportError(
        "axonpush.telemetry requires the 'otel' extra. Install it with: pip install axonpush[otel]"
    ) from None

from requests import Session

from axonpush._config import Settings
from axonpush._failures import LossLog
from axonpush._redaction import mask_credentials
from axonpush.integrations._publisher import detect_serverless

if TYPE_CHECKING:
    from opentelemetry.sdk.trace import ReadableSpan
    from opentelemetry.trace import Span, Tracer

__all__ = [
    "TelemetryHandle",
    "configure_telemetry",
    "genai_span",
    "record_genai_content",
    "record_genai_response",
]

_internal_logger = _stdlib_logging.getLogger("axonpush")

_SHUTDOWN_TIMEOUT_S = 5.0
_LOSS_INTERVAL_S = 60.0

#: Live processors per provider, so that a second ``configure_telemetry`` call
#: for the same destination returns the processor that receives the spans.
_INSTALLED: "WeakKeyDictionary[TracerProvider, dict[tuple[Any, ...], _SpanProcessor]]" = (
    WeakKeyDictionary()
)


class TelemetryHandle:
    """Handle over the span processor installed by :func:`configure_telemetry`."""

    def __init__(
        self,
        *,
        provider: TracerProvider,
        processor: "_SpanProcessor",
        owns_provider: bool,
        settings: Settings,
    ) -> None:
        self._provider = provider
        self._processor = processor
        self._owns_provider = owns_provider
        self._settings = settings

    @property
    def dropped(self) -> int:
        """Spans that never reached the server, for any reason.

        Spans still being sent when :meth:`shutdown` runs out of time are included.
        """
        return self._processor.lost

    def flush(self, timeout_ms: int = 2000) -> bool:
        """Block until buffered spans are exported, or until ``timeout_ms``.

        Returns ``True`` if the spans were exported within the timeout, and
        ``False`` when it ran out or the server did not accept them. Call this
        at the end of each invocation on serverless platforms where the
        container is frozen between calls.
        """
        return bool(self._processor.force_flush(timeout_ms))

    def shutdown(self) -> None:
        """Flush for at most 5 seconds, then stop the processor. Idempotent."""
        self._processor.shutdown()

    def tracer(self, name: str = "axonpush") -> "Tracer":
        """Return a tracer from the underlying provider."""
        tracer: "Tracer" = self._provider.get_tracer(name)
        return tracer


def configure_telemetry(
    *,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    channel_id: Optional[str] = None,
    service_name: Optional[str] = None,
    environment: Optional[str] = None,
    service_version: Optional[str] = None,
    tracer_provider: Optional[TracerProvider] = None,
    client: Any = None,
    redact_keys: Optional[Sequence[str]] = None,
    timeout: Optional[float] = None,
    max_queue_size: Optional[int] = None,
    max_export_batch_size: Optional[int] = None,
    schedule_delay_millis: Optional[float] = None,
) -> TelemetryHandle:
    """Install an OTLP span processor that ships GenAI spans to AxonPush.

    Resolution order for ``base_url`` / ``api_key`` / ``channel_id`` /
    ``environment`` is argument, then ``client``, then the matching
    ``AXONPUSH_*`` environment variable.

    ``environment`` is sent as ``X-Axonpush-Environment`` with every export, so
    it also applies when the provider already exists. ``timeout`` limits one
    export in seconds, retries included. ``max_queue_size``,
    ``max_export_batch_size`` and ``schedule_delay_millis`` configure the batch
    processor. All four fall back to the standard ``OTEL_*`` variables.

    A second call for the same provider and destination returns a handle on the
    processor that is already installed and leaves its settings as they are.

    Provider selection:
        * ``tracer_provider`` given: attach to it.
        * global provider is already a real SDK ``TracerProvider``: attach
          our processor to it (never replace).
        * otherwise: create a new provider with a resource describing the
          service and set it as the global provider.

    The returned :class:`TelemetryHandle` carries ``redact_keys`` for use by
    :func:`record_genai_content`.
    """
    settings_kwargs: dict[str, Any] = {}
    if redact_keys is not None:
        settings_kwargs["redact_keys"] = list(redact_keys)
    if base_url is not None:
        settings_kwargs["base_url"] = base_url
    if api_key is not None:
        settings_kwargs["api_key"] = api_key
    if client is not None:
        settings_kwargs.setdefault("base_url", client._settings.base_url)
        settings_kwargs.setdefault("api_key", client._settings.api_key)
        if environment is None:
            environment = client._settings.environment
    if environment is not None:
        settings_kwargs["environment"] = environment
    settings = Settings(**settings_kwargs)
    base = str(settings.base_url).rstrip("/")
    resolved_api_key = settings.api_key.get_secret_value() if settings.api_key else None
    resolved_channel = channel_id or os.environ.get("AXONPUSH_CHANNEL_ID")
    endpoint = f"{base}/v1/traces"

    provider, owns_provider = _resolve_provider(
        tracer_provider,
        service_name=service_name,
        environment=settings.environment,
        service_version=service_version,
    )

    processor = _install_processor(
        provider,
        endpoint=endpoint,
        api_key=resolved_api_key,
        channel_id=resolved_channel,
        environment=settings.environment,
        client=client,
        timeout=timeout,
        max_queue_size=max_queue_size,
        max_export_batch_size=max_export_batch_size,
        schedule_delay_millis=schedule_delay_millis,
    )

    if detect_serverless() is not None:
        _internal_logger.info(
            "AxonPush telemetry detected a serverless host. The batch "
            "processor's atexit flush is unreliable when the container is "
            "frozen. Call handle.flush() at the end of each invocation."
        )

    return TelemetryHandle(
        provider=provider,
        processor=processor,
        owns_provider=owns_provider,
        settings=settings,
    )


def _resolve_provider(
    tracer_provider: Optional[TracerProvider],
    *,
    service_name: Optional[str],
    environment: Optional[str],
    service_version: Optional[str],
) -> Tuple[TracerProvider, bool]:
    if tracer_provider is not None:
        return tracer_provider, False

    current = _trace_api.get_tracer_provider()
    if isinstance(current, TracerProvider):
        return current, False

    attrs: dict[str, Any] = {}
    if service_name is not None:
        attrs["service.name"] = service_name
    if environment is not None:
        attrs["deployment.environment.name"] = environment
    if service_version is not None:
        attrs["service.version"] = service_version
    provider = TracerProvider(resource=Resource.create(attrs))
    _trace_api.set_tracer_provider(provider)
    return provider, True


class _Session(Session):
    """Makes the exporter retry every 5xx answer.

    OpenTelemetry retries only 502, 503 and 504, but a proxy such as Cloudflare
    answers 520 to 530 while the server behind it is unreachable.
    """

    def __init__(self) -> None:
        super().__init__()
        # The exporter's default redirects would send X-API-Key to the target.
        self.max_redirects = 0
        self.failure: Optional[str] = None

    def send(self, request: Any, **kwargs: Any) -> Any:
        self.failure = None
        try:
            response = super().send(request, **kwargs)
        except Exception as exc:
            self.failure = type(exc).__name__
            raise
        if response.status_code >= 400:
            self.failure = f"HTTP {response.status_code}"
        if response.status_code >= 500:
            response.status_code = 503
        return response


_exporting = threading.local()


def _not_exporting(record: _stdlib_logging.LogRecord) -> bool:
    """Hold back OpenTelemetry's line per failed batch; losses are reported per interval."""
    if not getattr(_exporting, "active", False):
        return True
    _exporting.record = record
    return False


_stdlib_logging.getLogger(OTLPSpanExporter.__module__).addFilter(_not_exporting)


class _Exporter(SpanExporter):
    """Counts the spans that are not delivered, which OpenTelemetry does not report."""

    def __init__(self, exporter: OTLPSpanExporter, session: _Session, queue_size: int) -> None:
        self._exporter = exporter
        self._session = session
        self._queue_size = queue_size
        self._losses = LossLog(_internal_logger, "span", _LOSS_INTERVAL_S)
        self._stopped = False
        self._closed = False
        self._clear()

    def _clear(self) -> None:
        self._pid = os.getpid()
        self._lock = threading.Lock()
        self.draining = threading.Lock()
        self._queued: deque[float] = deque()
        self._sending: list[float] = []

    def _check_fork(self) -> None:
        # The batch processor starts with an empty queue in a forked child.
        if self._pid != os.getpid():
            self._clear()

    @property
    def lost(self) -> int:
        return self._losses.total

    def _lose(self, cause: str, message: str, times: Sequence[float], level: int) -> None:
        if times:
            self._losses.add(
                cause, message, len(times), first=min(times), last=max(times), level=level
            )

    def admit(self, span: "ReadableSpan") -> bool:
        """Whether the batch processor may queue ``span``; if not, it is counted as lost.

        A span is noted before it enters the batch processor's queue and removed
        after it left, so that queue never overflows and drops spans unseen.
        """
        self._check_fork()
        ended = _end_time(span)
        with self._lock:
            stopped = self._stopped
            if not stopped and len(self._queued) < self._queue_size:
                self._queued.append(ended)
                return True
        if stopped:
            cause, message = "stopped", "axonpush telemetry was already shut down"
        else:
            cause = "full"
            message = f"axonpush telemetry queue full (capacity={self._queue_size})"
        self._lose(cause, message, [ended], _stdlib_logging.WARNING)
        return False

    def export(self, spans: Sequence["ReadableSpan"]) -> SpanExportResult:
        self._check_fork()
        with self._lock:
            # Empty after abandon(), which has already counted these spans.
            count = min(len(spans), len(self._queued))
            self._sending = [self._queued.popleft() for _ in range(count)]
        self._session.failure = None
        _exporting.record = None
        failure: Optional[str] = None
        _exporting.active = True
        try:
            result: SpanExportResult = self._exporter.export(spans)
        except Exception as exc:
            result, failure = SpanExportResult.FAILURE, type(exc).__name__
        finally:
            _exporting.active = False
        with self._lock:
            sending, self._sending = self._sending, []
        if result is not SpanExportResult.SUCCESS and sending:
            failure = self._session.failure or failure
            cause = failure
            record: Optional[_stdlib_logging.LogRecord] = _exporting.record
            if failure is None and record is not None:
                # The text holds sizes that differ per batch, its template does not.
                cause, failure = str(record.msg), record.getMessage().rstrip(".")
            failure = failure or "the exporter gave up"
            refused = failure.startswith("HTTP 4") and failure != "HTTP 429"
            self._lose(
                cause or failure,
                f"axonpush telemetry export failed: {failure}",
                sending,
                _stdlib_logging.ERROR if refused else _stdlib_logging.WARNING,
            )
        return result

    def stop(self) -> None:
        """Admit no more spans."""
        self._check_fork()
        with self._lock:
            self._stopped = True

    def abandon(self) -> None:
        """Count every span that is still here as lost."""
        with self._lock:
            left = [*self._sending, *self._queued]
            self._sending = []
            self._queued.clear()
        self._lose(
            "shutdown",
            "axonpush telemetry stopped before every span was exported",
            left,
            _stdlib_logging.WARNING,
        )

    def shutdown(self) -> None:
        if not self._closed:
            self._closed = True
            shutdown: Callable[[], None] = self._exporter.shutdown
            shutdown()

    def report(self) -> None:
        self._losses.report()

    def force_flush(self, timeout_millis: int = 30000) -> bool:
        return True


def _end_time(span: "ReadableSpan") -> float:
    return span.end_time / 1e9 if span.end_time else time.time()


def _queue_size(configured: Optional[int]) -> int:
    if configured is not None:
        return configured
    try:
        return int(os.environ.get("OTEL_BSP_MAX_QUEUE_SIZE") or 2048)
    except ValueError:
        return 2048


def _run_within(task: Callable[[], object], seconds: float) -> bool:
    """Run ``task`` on a daemon thread and stop waiting for it after ``seconds``."""
    thread = threading.Thread(target=task, name="axonpush-telemetry", daemon=True)
    try:
        thread.start()
    except RuntimeError:
        # Python refuses new threads late in interpreter shutdown.
        return False
    thread.join(seconds)
    return not thread.is_alive()


class _SpanProcessor(BatchSpanProcessor):
    """A batch processor whose flush and shutdown keep to their time budget.

    OpenTelemetry's ``force_flush`` ignores its timeout, and its ``shutdown``
    waits up to 30 seconds.
    """

    def __init__(
        self, exporter: OTLPSpanExporter, session: _Session, client: Any, **options: Any
    ) -> None:
        self._delivery = _Exporter(exporter, session, _queue_size(options.get("max_queue_size")))
        super().__init__(self._delivery, **options)
        self._context_client = client
        self.closed = False

    def on_start(self, span: Any, parent_context: Any = None) -> None:
        if self._context_client is not None:
            from axonpush.request_context import attributes, current_context

            try:
                for key, value in attributes(current_context(self._context_client)).items():
                    span.set_attribute(key, json.dumps(value) if isinstance(value, dict) else value)
            except Exception as exc:
                _internal_logger.warning("axonpush request context left off a span: %s", exc)
        super().on_start(span, parent_context)

    def on_end(self, span: "ReadableSpan") -> None:
        if span.context is not None and span.context.trace_flags.sampled:
            if not self._delivery.admit(span):
                self._drain()
                return
        super().on_end(span)

    def _drain(self) -> None:
        """Export a full queue now.

        The batch processor wakes when a span enters its queue. It can miss that
        signal, and a full queue takes no span that would repeat it.
        """
        draining = self._delivery.draining
        if self.closed or not draining.acquire(blocking=False):
            return

        def drain() -> None:
            try:
                BatchSpanProcessor.force_flush(self)
            finally:
                draining.release()

        try:
            threading.Thread(target=drain, name="axonpush-telemetry", daemon=True).start()
        except RuntimeError:
            draining.release()

    @property
    def lost(self) -> int:
        return self._delivery.lost

    def force_flush(self, timeout_millis: Optional[int] = None) -> bool:
        if self.closed:
            return False
        budget = _SHUTDOWN_TIMEOUT_S if timeout_millis is None else timeout_millis / 1000
        lost = self._delivery.lost
        finished = _run_within(super().force_flush, budget)
        return finished and self._delivery.lost == lost

    def shutdown(self) -> None:
        if self.closed:
            return
        self.closed = True
        self._delivery.stop()
        _run_within(super().shutdown, _SHUTDOWN_TIMEOUT_S)
        self._delivery.abandon()
        self._delivery.shutdown()
        self._delivery.report()


def _install_processor(
    provider: TracerProvider,
    *,
    endpoint: str,
    api_key: Optional[str],
    channel_id: Optional[str],
    environment: Optional[str] = None,
    client: Any = None,
    timeout: Optional[float] = None,
    max_queue_size: Optional[int] = None,
    max_export_batch_size: Optional[int] = None,
    schedule_delay_millis: Optional[float] = None,
) -> _SpanProcessor:
    key = (endpoint, api_key, channel_id, environment, id(client))
    installed = _INSTALLED.setdefault(provider, {})
    existing = installed.get(key)
    if existing is not None and not existing.closed:
        return existing

    headers: dict[str, str] = {}
    if api_key is not None:
        headers["X-Public-Token" if api_key.startswith("pt_") else "X-API-Key"] = api_key
    if channel_id is not None:
        headers["X-Axonpush-Channel"] = channel_id
    if environment is not None:
        headers["X-Axonpush-Environment"] = environment

    session = _Session()
    exporter = OTLPSpanExporter(
        session=session,
        endpoint=endpoint,
        headers=headers,
        timeout=timeout,
        compression=Compression.Gzip,
    )
    processor = _SpanProcessor(
        exporter,
        session,
        client,
        max_queue_size=max_queue_size,
        max_export_batch_size=max_export_batch_size,
        schedule_delay_millis=schedule_delay_millis,
    )
    provider.add_span_processor(processor)
    installed[key] = processor
    return processor


# --- GenAI semantic-convention helpers ------------------------------------


@contextmanager
def genai_span(
    tracer: "Tracer",
    *,
    operation: str,
    request_model: str,
    system: Optional[str] = None,
    agent_name: Optional[str] = None,
    name: Optional[str] = None,
) -> Iterator["Span"]:
    """Start a CLIENT span for a GenAI operation, named per semconv.

    The span name defaults to ``"{operation} {request_model}"``. Sets
    ``gen_ai.operation.name``, ``gen_ai.request.model`` and, when provided,
    ``gen_ai.system`` / ``gen_ai.provider.name`` and ``gen_ai.agent.name``.
    """
    span_name = name or f"{operation} {request_model}"
    attributes: dict[str, Any] = {
        "gen_ai.operation.name": operation,
        "gen_ai.request.model": request_model,
    }
    if system is not None:
        attributes["gen_ai.system"] = system
        attributes["gen_ai.provider.name"] = system
    if agent_name is not None:
        attributes["gen_ai.agent.name"] = agent_name

    with tracer.start_as_current_span(
        span_name, kind=_trace_api.SpanKind.CLIENT, attributes=attributes
    ) as span:
        yield span


def record_genai_response(
    span: "Span",
    *,
    response_model: Optional[str] = None,
    finish_reasons: Optional[Sequence[str]] = None,
    input_tokens: Optional[int] = None,
    output_tokens: Optional[int] = None,
    reasoning_tokens: Optional[int] = None,
    cache_read_tokens: Optional[int] = None,
    cache_write_tokens: Optional[int] = None,
) -> None:
    """Record GenAI response and usage attributes on ``span``."""
    attributes = {
        "gen_ai.response.model": response_model,
        "gen_ai.response.finish_reasons": list(finish_reasons) if finish_reasons else None,
        "gen_ai.usage.input_tokens": input_tokens,
        "gen_ai.usage.output_tokens": output_tokens,
        "gen_ai.usage.reasoning.output_tokens": reasoning_tokens,
        "gen_ai.usage.cache_read.input_tokens": cache_read_tokens,
        "gen_ai.usage.cache_creation.input_tokens": cache_write_tokens,
    }
    for key, value in attributes.items():
        if value is not None:
            span.set_attribute(key, value)


def record_genai_content(
    span: "Span",
    *,
    input_messages: Optional[Any] = None,
    output_messages: Optional[Any] = None,
    system_instructions: Optional[Any] = None,
    tool_definitions: Optional[Any] = None,
    tool_call_arguments: Optional[Any] = None,
    tool_call_result: Optional[Any] = None,
    handle: Optional[TelemetryHandle] = None,
    redact_keys: Optional[Sequence[str]] = None,
) -> None:
    """Record GenAI content on ``span`` in full, under the semconv attribute names.

    Sets ``gen_ai.input.messages``, ``gen_ai.output.messages``,
    ``gen_ai.system_instructions``, ``gen_ai.tool.definitions``,
    ``gen_ai.tool.call.arguments`` and ``gen_ai.tool.call.result``. Strings
    are kept as given; structured values are JSON-encoded. Only credentials
    are masked, with ``redact_keys`` taken from ``handle`` when given.
    """
    extra = handle._settings.redact_keys if handle is not None else (redact_keys or ())
    for key, value in (
        ("gen_ai.input.messages", input_messages),
        ("gen_ai.output.messages", output_messages),
        ("gen_ai.system_instructions", system_instructions),
        ("gen_ai.tool.definitions", tool_definitions),
        ("gen_ai.tool.call.arguments", tool_call_arguments),
        ("gen_ai.tool.call.result", tool_call_result),
    ):
        if value is None:
            continue
        try:
            masked = mask_credentials(value, extra)
            text = masked if isinstance(masked, str) else json.dumps(masked, default=str)
        except Exception as exc:
            _internal_logger.warning("axonpush could not record %s: %s", key, exc)
            continue
        span.set_attribute(key, text)
