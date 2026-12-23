"""Trace propagation primitives for the AxonPush SDK.

A :class:`TraceContext` carries a W3C 32-hex ``trace_id`` plus a random W3C-compatible span-id
generator. The current context is stored in a :class:`~contextvars.ContextVar`
so each asyncio task — and each thread that copies the parent's context —
sees its own value.

The transport layer reads the current context and injects
``X-Axonpush-Trace-Id`` on outgoing requests when one is set.
"""

from __future__ import annotations

import hashlib
import secrets
import uuid
from contextvars import ContextVar, Token
from dataclasses import dataclass, field, replace

_current_trace: ContextVar["TraceContext | None"] = ContextVar("_current_trace", default=None)


def active_otel_span_ids() -> tuple[str, str] | None:
    """Trace and span id of the active OpenTelemetry span, when there is one."""
    try:
        from opentelemetry import trace as otel_trace
    except ImportError:
        return None
    ctx = otel_trace.get_current_span().get_span_context()
    if not ctx.is_valid:
        return None
    return format(ctx.trace_id, "032x"), format(ctx.span_id, "016x")


def _new_trace_id() -> str:
    """The active OpenTelemetry trace id when a span is running, else a fresh W3C trace id."""
    try:
        from opentelemetry import trace as otel_trace

        ctx = otel_trace.get_current_span().get_span_context()
        if ctx.is_valid:
            return format(ctx.trace_id, "032x")
    except ImportError:
        pass
    return uuid.uuid4().hex


@dataclass
class TraceContext:
    """A correlation context shared across SDK calls.

    Attributes:
        trace_id: A W3C 32-hex trace id. Generated automatically when not supplied,
            from the active OpenTelemetry span when there is one.
        implicit: True when the SDK created the context for its own events and
            nobody asked for it. It must not tie unrelated runs together.
    """

    trace_id: str = field(default_factory=_new_trace_id)
    implicit: bool = field(default=False, repr=False, compare=False)

    def next_span_id(self) -> str:
        """Return a fresh W3C-compatible span identifier.

        Returns:
            A non-zero 16-character lowercase hexadecimal string.
        """
        return secrets.token_hex(8)

    def w3c_trace_id(self) -> str:
        """Return this context's identifier as a W3C 32-hex trace id."""
        compact = self.trace_id.replace("-", "").lower()
        if len(compact) == 32 and compact != "0" * 32:
            try:
                int(compact, 16)
            except ValueError:
                pass
            else:
                return compact
        return hashlib.sha256(self.trace_id.encode()).hexdigest()[:32]

    def traceparent(self, span_id: str | None = None) -> str:
        """Build a sampled W3C ``traceparent`` header."""
        resolved_span_id = span_id or self.next_span_id()
        return f"00-{self.w3c_trace_id()}-{resolved_span_id}-01"


def get_or_create_trace(trace_id: str | None = None) -> TraceContext:
    """Return the current trace, creating one if necessary.

    Args:
        trace_id: When provided, install a new context with this id and
            return it (overwriting any existing context). When ``None``,
            return the current context, or create one if no context is
            active in the current task/thread.

    Returns:
        The active :class:`TraceContext`.
    """
    if trace_id is not None:
        ctx = TraceContext(trace_id=trace_id)
        _current_trace.set(ctx)
        return ctx

    existing = _current_trace.get()
    if existing is not None and not existing.implicit:
        return existing

    ctx = replace(existing, implicit=False) if existing is not None else TraceContext()
    _current_trace.set(ctx)
    return ctx


def _ambient_trace(trace_id: str | None = None) -> TraceContext:
    """``get_or_create_trace`` for the SDK's own events: a new context is marked implicit."""
    existing = _current_trace.get()
    if existing is not None and trace_id in (None, existing.trace_id):
        return existing
    implicit = existing is None or existing.implicit
    ctx = TraceContext(implicit=implicit) if trace_id is None else TraceContext(trace_id, implicit)
    _current_trace.set(ctx)
    return ctx


def current_trace() -> TraceContext | None:
    """Return the active :class:`TraceContext`, or ``None`` if none is set."""
    return _current_trace.get()


def set_current_trace(ctx: TraceContext) -> Token[TraceContext | None]:
    """Install ``ctx`` as the current trace and return a reset token.

    Args:
        ctx: The context to make active in the current task/thread.

    Returns:
        A :class:`~contextvars.Token` suitable for passing back to
        :func:`_clear_current_trace` to restore the previous value.
    """
    return _current_trace.set(ctx)


def _clear_current_trace(token: Token[TraceContext | None]) -> None:
    """Reset the current trace to whatever was active before ``token``."""
    _current_trace.reset(token)


__all__ = [
    "TraceContext",
    "current_trace",
    "get_or_create_trace",
    "set_current_trace",
]
