"""Telemetry writes never raise by default; facts, reads and management calls always do."""

from __future__ import annotations

import logging
from typing import Any

import httpx
import pytest
import respx

from axonpush import (
    APIConnectionError,
    AsyncAxonPush,
    AuthenticationError,
    AxonPush,
    AxonPushError,
    FactsInputBody,
    ServerError,
    ValidationError,
)

BASE = "http://policy.example.test"
OPTIONS: dict[str, Any] = {"base_url": BASE, "api_key": "ak_synthetic", "max_retries": 0}
FACTS = FactsInputBody.from_dict(
    {"workflow": "booking", "input": {"case_id": "c", "facts": [], "coverage": []}}
)
FAILURES = [
    httpx.Response(401, json={"title": "bad key"}),
    httpx.Response(429, json={"title": "slow down"}),
    httpx.Response(503, json={"title": "down"}),
    httpx.Response(200, text="<html>a proxy page</html>"),
    httpx.ConnectError("refused"),
]


def _writes(client: Any) -> list[Any]:
    return [
        lambda: client.events.publish("e", {}, "ch"),
        lambda: client.observe("ws", "accepted"),
        lambda: client.identify("ws", "user", "u", {}),
        lambda: client.group("ws", "company", "c", {}),
    ]


@pytest.mark.parametrize("failure", FAILURES, ids=["401", "429", "503", "html", "refused"])
def test_writes_return_none_and_log(failure: Any, caplog: pytest.LogCaptureFixture) -> None:
    with respx.mock() as router, AxonPush(**OPTIONS) as client:
        router.route().mock(
            **(
                {"side_effect": failure}
                if isinstance(failure, Exception)
                else {"return_value": failure}
            )
        )
        for write in _writes(client):
            assert write() is None
    assert any(r.name == "axonpush.publisher" for r in caplog.records)


async def test_async_writes_return_none() -> None:
    with respx.mock() as router:
        router.route().mock(return_value=httpx.Response(503))
        async with AsyncAxonPush(**OPTIONS) as client:
            for write in _writes(client):
                assert await write() is None


def test_writes_raise_when_fail_open_is_off() -> None:
    with respx.mock() as router, AxonPush(**OPTIONS, fail_open=False) as client:
        router.route().mock(return_value=httpx.Response(503))
        for write in _writes(client):
            with pytest.raises(ServerError):
                write()


FACT_FAILURES = [
    ({"return_value": httpx.Response(422, json={"title": "bad fact"})}, ValidationError),
    ({"side_effect": httpx.ConnectError("refused")}, APIConnectionError),
]


@pytest.mark.parametrize(("mock", "error"), FACT_FAILURES, ids=["422", "refused"])
def test_facts_raise_by_default(mock: dict[str, Any], error: type[AxonPushError]) -> None:
    scope = {"workspace_id": "ws", "environment": "dev"}
    with respx.mock() as router, AxonPush(**OPTIONS) as client:
        router.route().mock(**mock)
        with pytest.raises(error):
            client.workflows.facts("ws", FACTS)
        with client.with_context(**scope) as scoped, pytest.raises(error):
            scoped.facts("booking", {"case_id": "c", "facts": [], "coverage": []})


@pytest.mark.parametrize(("mock", "error"), FACT_FAILURES, ids=["422", "refused"])
async def test_async_facts_raise_by_default(
    mock: dict[str, Any], error: type[AxonPushError]
) -> None:
    with respx.mock() as router:
        router.route().mock(**mock)
        async with AsyncAxonPush(**OPTIONS) as client:
            with pytest.raises(error):
                await client.workflows.facts("ws", FACTS)


def test_reads_and_management_calls_stay_strict() -> None:
    with respx.mock() as router, AxonPush(**OPTIONS) as client:
        router.route().mock(side_effect=httpx.ConnectError("refused"))
        for call in (client.traces.list, client.apps.list, client.capabilities.get):
            with pytest.raises(APIConnectionError):
                call()
        router.route().mock(return_value=httpx.Response(401))
        with pytest.raises(AuthenticationError):
            client.apps.create("demo")


def test_first_failure_is_logged_right_after_boot(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    from axonpush import _failures

    monkeypatch.setattr(_failures.time, "monotonic", lambda: 5.0)
    caplog.set_level(logging.WARNING)
    for _ in range(3):
        _failures._log_publish_failure(AxonPushError("down"), lost=7)
    assert [r.getMessage().count("7 records lost") for r in caplog.records] == [1]


@pytest.mark.parametrize("status", [200, 201, 202])
def test_any_2xx_parses_as_the_success_model(status: int) -> None:
    receipt = {
        "sourceEventId": "s1",
        "status": "stored",
        "receivedAt": "2026-10-03T00:00:01Z",
        "projectedAt": None,
    }
    with respx.mock() as router, AxonPush(**OPTIONS, fail_open=False) as client:
        router.post(f"{BASE}/workspaces/ws/observations").respond(
            status, json={"receipts": [receipt], "dropped": [], "dropCount": 0}
        )
        router.post(f"{BASE}/event").respond(204)
        report = client.observe("ws", "accepted")
        assert report is not None and report.receipts[0].source_event_id == "s1"
        assert client.events.publish("e", {}, "ch") is None


@pytest.mark.parametrize("factory", [AxonPush, AsyncAxonPush])
def test_removed_constructor_arguments_are_ignored_with_a_warning(factory: Any) -> None:
    with pytest.warns(DeprecationWarning) as caught:
        client = factory(**OPTIONS, content_capture_mode="metadata_only", max_content_length=8000)
    assert [str(w.message).split(" ")[0] for w in caught] == [
        "content_capture_mode",
        "max_content_length",
    ]
    assert all(w.filename == __file__ for w in caught)
    assert client._redact_telemetry({"output": "kept"}) == {"output": "kept"}


def test_retries_need_a_deduplicated_write() -> None:
    options = {**OPTIONS, "max_retries": 1, "fail_open": False}
    with respx.mock() as router, AxonPush(**options) as client:
        route = router.route().mock(return_value=httpx.Response(503))
        for call, attempts in (
            (lambda: client.events.publish("e", {}, "ch"), 2),
            (lambda: client.observe("ws", "accepted"), 2),
            (lambda: client.apps.list(), 2),
            (lambda: client.workflows.facts("ws", FACTS), 1),
            (lambda: client.apps.create("demo"), 1),
        ):
            route.reset()
            with pytest.raises(ServerError):
                call()
            assert route.call_count == attempts
