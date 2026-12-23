"""One trace per root run for handlers that outlive a single run."""

from __future__ import annotations

from collections import OrderedDict
from threading import Lock
from typing import Optional
from uuid import UUID, uuid4

from axonpush._tracing import active_otel_span_ids, current_trace, get_or_create_trace

_MAX_RUNS = 10_000


class RunTraces:
    """Maps each LangChain run to the trace of its root run.

    A handler is usually built once and shared by every request, so the trace has
    to follow the run and not the handler. A root run joins the active
    OpenTelemetry trace or the trace the caller bound with ``with_context`` or
    ``get_or_create_trace``. Otherwise its ``run_id`` is the trace id. A trace id
    given to the handler is used for every run.
    """

    def __init__(self, trace_id: Optional[str]) -> None:
        self._fixed = get_or_create_trace(trace_id).trace_id if trace_id is not None else None
        self._runs: OrderedDict[UUID, str] = OrderedDict()
        self._lock = Lock()

    def trace_id(self, run_id: Optional[UUID], parent_run_id: Optional[UUID]) -> str:
        if self._fixed is not None:
            return self._fixed
        with self._lock:
            for known in (run_id, parent_run_id):
                if known is not None and known in self._runs:
                    self._runs.move_to_end(known)
                    trace_id = self._runs[known]
                    break
            else:
                trace_id = _root_trace_id(parent_run_id or run_id or uuid4())
            for run in (parent_run_id, run_id):
                if run is not None:
                    self._runs[run] = trace_id
            while len(self._runs) > _MAX_RUNS:
                self._runs.popitem(last=False)
            return trace_id


def _root_trace_id(root: UUID) -> str:
    otel = active_otel_span_ids()
    if otel is not None:
        return otel[0]
    bound = current_trace()
    if bound is not None and not bound.implicit:
        return bound.trace_id
    return root.hex
