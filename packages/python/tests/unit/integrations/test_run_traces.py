"""A shared handler gives every root run its own trace."""

from __future__ import annotations

import asyncio
import contextvars
import json
import re
import uuid
from typing import Any

import httpx
import pytest

pytest.importorskip("langchain_core")

from langchain_core.runnables import RunnableLambda  # noqa: E402

from axonpush import AxonPush, get_or_create_trace  # noqa: E402
from axonpush.integrations import _run_traces  # noqa: E402
from axonpush.integrations._run_traces import RunTraces  # noqa: E402
from axonpush.integrations._utils import log_trace_ids  # noqa: E402
from axonpush.integrations.langchain import (  # noqa: E402
    AsyncAxonPushCallbackHandler,
    AxonPushCallbackHandler,
)

from .conftest import FakeAsyncClient, FakeSyncClient  # noqa: E402


def _handlers() -> list[Any]:
    found: list[Any] = [AxonPushCallbackHandler]
    try:
        from axonpush.integrations.deepagents import AxonPushDeepAgentHandler
    except ImportError:
        return found
    return [*found, AxonPushDeepAgentHandler]


def _chain() -> Any:
    return RunnableLambda(lambda x: x + 1) | RunnableLambda(lambda x: x * 2)


def _traces(calls: list[dict[str, Any]]) -> dict[str, set[str]]:
    """Trace ids seen under each root run."""
    parents = {c["span_id"]: c.get("parent_span_id") for c in calls}
    result: dict[str, set[str]] = {}
    for call in calls:
        root = call["span_id"]
        while parents.get(root):
            root = parents[root]  # type: ignore[assignment]
        result.setdefault(root, set()).add(call["trace_id"])
    return result


@pytest.mark.parametrize("handler_class", _handlers())
def test_real_runs_get_one_trace_each(handler_class: Any) -> None:
    client = FakeSyncClient()
    handler = handler_class(client, "ch", mode="sync")
    log_trace_ids()
    for value in range(3):
        _chain().invoke(value, config={"callbacks": [handler]})
    traces = _traces(client.events.calls)
    assert len(client.events.calls) == 18
    assert [len(ids) for ids in traces.values()] == [1, 1, 1]
    flat = {next(iter(ids)) for ids in traces.values()}
    assert flat == {root.replace("-", "") for root in traces}
    assert all(re.fullmatch(r"[0-9a-f]{32}", trace) for trace in flat)


async def test_concurrent_async_runs_do_not_share_a_trace() -> None:
    client = FakeAsyncClient()
    handler = AsyncAxonPushCallbackHandler(client, "ch")
    await asyncio.gather(*(_chain().ainvoke(i, config={"callbacks": [handler]}) for i in range(4)))
    assert await handler._publisher.flush()  # type: ignore[union-attr]
    traces = _traces(client.events.calls)
    assert len(traces) == 4
    assert len({t for ids in traces.values() for t in ids}) == 4
    await handler.aclose()


def test_a_trace_given_to_the_handler_covers_every_run() -> None:
    traces = RunTraces("fixed-id")
    assert {traces.trace_id(uuid.uuid4(), None) for _ in range(3)} == {"fixed-id"}


def test_a_run_joins_the_trace_the_caller_bound() -> None:
    traces = RunTraces(None)
    client = AxonPush(api_key="ak_test")
    trace_id = "1" * 32
    with client.with_context(workspace_id="ws", environment="dev", trace_id=trace_id):
        assert traces.trace_id(uuid.uuid4(), None) == trace_id
    outside = uuid.uuid4()
    assert traces.trace_id(outside, None) == outside.hex
    log_trace_ids()
    bound = get_or_create_trace()
    assert traces.trace_id(uuid.uuid4(), None) == bound.trace_id


def test_scoped_events_and_runs_share_a_trace_after_earlier_telemetry() -> None:
    sent: list[dict[str, Any]] = []

    def answer(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        return httpx.Response(201, json={"eventId": "e", "status": "accepted"})

    def scenario() -> None:
        transport = httpx.MockTransport(answer)
        client = AxonPush(api_key="ak_test", http_client=httpx.Client(transport=transport))
        handler = AxonPushCallbackHandler(client, "ch", mode="sync")
        client.events.publish("before", {}, "ch")
        for _ in range(2):
            with client.with_context(workspace_id="ws", environment="dev"):
                client.events.publish("inside", {}, "ch")
                _chain().invoke(1, config={"callbacks": [handler]})

    contextvars.Context().run(scenario)
    before, first, second = sent[:1], sent[1:8], sent[8:]
    assert len(second) == 7
    traces = [{body["traceId"] for body in group} for group in (before, first, second)]
    assert [len(ids) for ids in traces] == [1, 1, 1]
    assert len(set.union(*traces)) == 3


def test_a_run_joins_the_active_otel_span() -> None:
    pytest.importorskip("opentelemetry.sdk")
    from opentelemetry.sdk.trace import TracerProvider

    traces = RunTraces(None)
    root, child = uuid.uuid4(), uuid.uuid4()
    with TracerProvider().get_tracer("t").start_as_current_span("request") as span:
        expected = format(span.get_span_context().trace_id, "032x")
        assert traces.trace_id(root, None) == expected
    assert traces.trace_id(child, root) == expected


def test_children_of_an_unseen_parent_stay_together() -> None:
    traces = RunTraces(None)
    parent = uuid.uuid4()
    assert {traces.trace_id(uuid.uuid4(), parent) for _ in range(3)} == {parent.hex}


def test_the_run_map_is_bounded(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_run_traces, "_MAX_RUNS", 5)
    traces = RunTraces(None)
    for _ in range(20):
        traces.trace_id(uuid.uuid4(), None)
    assert len(traces._runs) == 5
