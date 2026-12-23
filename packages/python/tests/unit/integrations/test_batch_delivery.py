"""Queued events reach the server in batches and every loss is accounted for."""

from __future__ import annotations

import asyncio
import json
import logging
import socket
import subprocess
import sys
import threading
import time
from collections.abc import Callable, Iterator
from typing import Any

import httpx
import pytest
import respx

from axonpush import AsyncAxonPush, AxonPush, ServerError
from axonpush.integrations import _delivery, _publisher
from axonpush.integrations._publisher import (
    AsyncBackgroundPublisher,
    BackgroundPublisher,
    OverflowPolicy,
    _rq_publish_job,
)
from axonpush.integrations.logging_handler import AxonPushLoggingHandler

BASE = "http://batch.example.test"
Answer = Callable[[str, dict[str, Any], httpx.Request], httpx.Response]


def accept(path: str, body: dict[str, Any], request: httpx.Request) -> httpx.Response:
    if path == "/event":
        return httpx.Response(201, json={"eventId": "e", "status": "accepted"})
    results = [{"index": i, "status": "accepted"} for i in range(len(body["events"]))]
    return httpx.Response(200, json={"results": results})


class Server:
    def __init__(self, answer: Answer = accept) -> None:
        self.answer = answer
        self.requests: list[tuple[str, dict[str, Any], str | None]] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        self.requests.append(
            (request.url.path, body, request.headers.get("x-axonpush-environment"))
        )
        return self.answer(request.url.path, body, request)

    @property
    def sizes(self) -> list[int]:
        return [len(body.get("events", [body])) for _, body, _ in self.requests]

    @property
    def names(self) -> list[str]:
        return [
            event["identifier"]
            for _, body, _ in self.requests
            for event in body.get("events", [body])
        ]


def client(server: Server, **overrides: Any) -> AxonPush:
    options: dict[str, Any] = {"base_url": BASE, "api_key": "ak_synthetic", "max_retries": 0}
    options.update(overrides)
    return AxonPush(**options, http_client=httpx.Client(transport=httpx.MockTransport(server)))


def event(name: Any, **extra: Any) -> dict[str, Any]:
    return {"identifier": str(name), "payload": {}, "channel_id": "ch", **extra}


@pytest.fixture(autouse=True)
def _no_backoff(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_delivery, "_delay", lambda attempt, error: 0.0)


@pytest.fixture
def publishers() -> Iterator[list[BackgroundPublisher]]:
    created: list[BackgroundPublisher] = []
    yield created
    for publisher in created:
        publisher.close(timeout=0)


def test_events_go_out_in_order_in_batches_of_fifty(publishers: list[Any]) -> None:
    server = Server()
    publisher = BackgroundPublisher(client(server))
    publishers.append(publisher)
    for i in range(120):
        publisher.submit(event(i))
    assert publisher.flush() is True
    assert server.names == [str(i) for i in range(120)]
    assert max(server.sizes) == 50 and len(server.requests) <= 5
    events = [e for _, body, _ in server.requests for e in body.get("events", [body])]
    assert len({e["dedupKey"] for e in events}) == 120
    assert all(e["traceId"] and e["occurredAt"] for e in events)
    assert publisher.dropped == 0


def test_a_partial_batch_waits_about_200ms(publishers: list[Any]) -> None:
    server = Server()
    publisher = BackgroundPublisher(client(server))
    publishers.append(publisher)
    started = time.monotonic()
    for i in range(3):
        publisher.submit(event(i))
    while not server.requests and time.monotonic() - started < 3:
        time.sleep(0.005)
    assert 0.15 <= time.monotonic() - started < 1.5
    assert server.sizes == [3]


def test_payloads_with_their_own_time_are_not_stamped(publishers: list[Any]) -> None:
    server = Server()
    publisher = BackgroundPublisher(client(server))
    publishers.append(publisher)
    publisher.submit({**event("log"), "payload": {"timeUnixNano": "1"}})
    publisher.flush()
    assert "occurredAt" not in server.requests[0][1]


def test_each_environment_gets_its_own_batch(publishers: list[Any]) -> None:
    server = Server()
    publisher = BackgroundPublisher(client(server, environment="prod"))
    publishers.append(publisher)
    for i in range(6):
        publisher.submit(event(i, environment="staging" if i % 2 else None))
    publisher.flush()
    assert sorted((env, size) for (_, _, env), size in zip(server.requests, server.sizes)) == [
        ("prod", 3),
        ("staging", 3),
    ]


def test_only_retryable_items_are_sent_again(
    publishers: list[Any], caplog: pytest.LogCaptureFixture
) -> None:
    def answer(path: str, body: dict[str, Any], request: httpx.Request) -> httpx.Response:
        if len(server.requests) > 1:
            return accept(path, body, request)
        verdicts = {"flaky": "retryable", "bad": "rejected"}
        return httpx.Response(
            200,
            json={
                "results": [
                    {
                        "index": i,
                        "status": verdicts.get(e["identifier"], "accepted"),
                        "errorCode": "event_rejected",
                    }
                    for i, e in enumerate(body["events"])
                ]
            },
        )

    server = Server(answer)
    publisher = BackgroundPublisher(client(server, max_retries=2))
    publishers.append(publisher)
    for name in ("ok", "flaky", "bad"):
        publisher.submit(event(name))
    assert publisher.flush()
    assert server.names == ["ok", "flaky", "bad", "flaky"]
    first, second = server.requests[0][1]["events"][1], server.requests[1][1]
    assert first["dedupKey"] == second["dedupKey"]
    assert (publisher.failed, publisher.dropped) == (1, 1)
    assert "event rejected (event_rejected)" in caplog.text


def test_one_malformed_event_does_not_take_its_batch_down(publishers: list[Any]) -> None:
    def answer(path: str, body: dict[str, Any], request: httpx.Request) -> httpx.Response:
        if any(e["identifier"] == "poison" for e in body.get("events", [body])):
            return httpx.Response(422, json={"title": "invalid"})
        delivered.extend(e["identifier"] for e in body.get("events", [body]))
        return accept(path, body, request)

    delivered: list[str] = []
    publisher = BackgroundPublisher(client(Server(answer), max_retries=3))
    publishers.append(publisher)
    names = [str(i) for i in range(20)]
    for name in [*names[:7], "poison", *names[7:]]:
        publisher.submit(event(name))
    assert publisher.flush()
    assert delivered == names
    assert publisher.failed == 1


def test_an_unencodable_event_is_counted_and_the_rest_arrive(publishers: list[Any]) -> None:
    server = Server()
    publisher = BackgroundPublisher(client(server))
    publishers.append(publisher)
    publisher.submit({**event("bad"), "payload": {"x": object()}})
    publisher.submit(event("caf\udce9"))
    publisher.submit(event("ok"))
    assert publisher.flush()
    assert server.names == ["caf?", "ok"]
    assert publisher.failed == 1


def test_large_events_split_the_batch_and_travel_alone(publishers: list[Any]) -> None:
    server = Server()
    publisher = BackgroundPublisher(client(server))
    publishers.append(publisher)
    for name, size in (("a", 600_000), ("b", 600_000), ("c", 2_000_000), ("d", 1)):
        publisher.submit({**event(name), "payload": {"text": "x" * size}})
    assert publisher.flush()
    assert server.names == ["a", "b", "c", "d"]
    assert all(path == "/event" for path, _, _ in server.requests)


def test_outage_is_counted_and_logged(
    publishers: list[Any], caplog: pytest.LogCaptureFixture
) -> None:
    def refuse(*_: Any) -> httpx.Response:
        raise httpx.ConnectError("refused")

    server = Server(refuse)
    publisher = BackgroundPublisher(client(server, max_retries=2, fail_open=True))
    publishers.append(publisher)
    for i in range(50):
        publisher.submit(event(i))
    assert publisher.flush()
    assert len(server.requests) == 3
    assert (publisher.failed, publisher.dropped) == (50, 50)
    assert [r for r in caplog.records if "50 records lost" in r.getMessage()]


def test_delivery_recovers_after_a_short_outage(publishers: list[Any]) -> None:
    def answer(path: str, body: dict[str, Any], request: httpx.Request) -> httpx.Response:
        if len(server.requests) < 3:
            return httpx.Response(503)
        return accept(path, body, request)

    server = Server(answer)
    publisher = BackgroundPublisher(client(server, max_retries=3))
    publishers.append(publisher)
    for i in range(5):
        publisher.submit(event(i))
    assert publisher.flush()
    assert server.sizes == [5, 5, 5]
    assert publisher.dropped == 0


def test_servers_without_the_batch_route_get_single_events(publishers: list[Any]) -> None:
    def answer(path: str, body: dict[str, Any], request: httpx.Request) -> httpx.Response:
        return accept(path, body, request) if path == "/event" else httpx.Response(404)

    server = Server(answer)
    publisher = BackgroundPublisher(client(server))
    publishers.append(publisher)
    for i in range(4):
        publisher.submit(event(i))
    assert publisher.flush()
    for i in range(4, 6):
        publisher.submit(event(i))
    assert publisher.flush()
    paths = [path for path, _, _ in server.requests]
    assert paths == ["/events/batch"] + ["/event"] * 6
    assert publisher.dropped == 0


def test_an_unknown_environment_is_not_mistaken_for_a_missing_route(
    publishers: list[Any],
) -> None:
    server = Server(lambda *_: httpx.Response(404, json={"title": "environment not found"}))
    publisher = BackgroundPublisher(client(server))
    publishers.append(publisher)
    for i in range(10):
        publisher.submit(event(i))
    assert publisher.flush()
    assert len(server.requests) == 2 and publisher.failed == 10
    server.answer = accept
    for i in range(3):
        publisher.submit(event(i))
    assert publisher.flush()
    assert server.requests[-1][0] == "/events/batch"


def test_flush_and_close_are_bounded(
    publishers: list[Any], monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    release = threading.Event()

    def hang(path: str, body: dict[str, Any], request: httpx.Request) -> httpx.Response:
        release.wait(10)
        return accept(path, body, request)

    monkeypatch.setattr(_publisher, "DEFAULT_FLUSH_TIMEOUT_S", 0.2)
    publisher = BackgroundPublisher(client(Server(hang)), shutdown_timeout=0.2)
    publishers.append(publisher)
    for i in range(80):
        publisher.submit(event(i))
    started = time.monotonic()
    assert publisher.flush() is False
    publisher.close()
    assert publisher.flush() is False
    publisher.flush(30)
    assert time.monotonic() - started < 1.5
    assert publisher.dropped == 30
    assert "closed with records still queued" in caplog.text
    publisher.submit(event("late"))
    assert publisher.dropped == 31
    release.set()


def test_block_policy_waits_for_room(publishers: list[Any]) -> None:
    server = Server()
    publisher = BackgroundPublisher(
        client(server), queue_size=2, overflow_policy=OverflowPolicy.BLOCK
    )
    publishers.append(publisher)
    for i in range(20):
        publisher.submit(event(i))
    assert publisher.flush()
    assert server.names == [str(i) for i in range(20)]
    assert publisher.dropped == 0


def test_exit_is_bounded_when_the_server_hangs() -> None:
    """logging.shutdown() flushes handlers after atexit, which used to wait for everything."""
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen(64)
        code = f"""
import logging, sys, time
from axonpush import AxonPush
from axonpush.integrations.logging_handler import AxonPushLoggingHandler
from axonpush.integrations.print_capture import setup_print_capture
options = dict(base_url="http://127.0.0.1:{listener.getsockname()[1]}", api_key="ak_x")
for _ in range(3):
    logging.getLogger("app").addHandler(
        AxonPushLoggingHandler(client=AxonPush(**options), channel_id="ch", shutdown_timeout=1)
    )
for i in range(200):
    logging.getLogger("app").warning("record %d", i)
sys.stderr.write("BODY-DONE\\n"); sys.stderr.flush()
print(time.time())
"""
        done = subprocess.run(
            [sys.executable, "-c", code], capture_output=True, text=True, timeout=60, check=True
        )
        assert time.time() - float(done.stdout) < 3
    assert "closed with records still queued" in done.stderr


def test_rq_jobs_raise_so_that_rq_retries_them() -> None:
    with respx.mock() as router:
        router.post(f"{BASE}/event").respond(503)
        with pytest.MonkeyPatch.context() as patch:
            patch.setenv("AXONPUSH_MAX_RETRIES", "0")
            with pytest.raises(ServerError):
                _rq_publish_job("ak_x", None, BASE, event("job"))


def async_client(server: Server, **overrides: Any) -> AsyncAxonPush:
    options: dict[str, Any] = {"base_url": BASE, "api_key": "ak_synthetic", "max_retries": 1}
    options.update(overrides)
    http = httpx.AsyncClient(transport=httpx.MockTransport(server))
    return AsyncAxonPush(**options, http_client=http)


async def test_async_publisher_batches_and_retries() -> None:
    def answer(path: str, body: dict[str, Any], request: httpx.Request) -> httpx.Response:
        if len(server.requests) == 1:
            return httpx.Response(503)
        return accept(path, body, request)

    server = Server(answer)
    publisher = AsyncBackgroundPublisher(async_client(server))
    for i in range(60):
        publisher.submit(event(i))
    assert await publisher.flush() is True
    assert server.sizes == [50, 50, 10]
    assert publisher.dropped == 0
    await publisher.aclose()


async def test_async_outage_is_counted(caplog: pytest.LogCaptureFixture) -> None:
    server = Server(lambda *_: httpx.Response(503))
    publisher = AsyncBackgroundPublisher(async_client(server))
    for i in range(5):
        publisher.submit(event(i))
    assert await publisher.flush()
    assert publisher.failed == 5
    assert "5 records lost" in caplog.text
    await publisher.aclose()


def test_async_queue_survives_a_new_event_loop() -> None:
    server = Server()
    publisher = AsyncBackgroundPublisher(async_client(server))

    async def submit() -> None:
        publisher.submit(event("first"))

    async def finish() -> None:
        publisher.submit(event("second"))
        assert await publisher.flush()

    asyncio.run(submit())
    assert server.names == []
    asyncio.run(finish())
    assert server.names == ["first", "second"]


def test_async_events_left_at_exit_are_reported(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.WARNING)
    publisher = AsyncBackgroundPublisher(async_client(Server()))

    async def submit() -> None:
        publisher.submit(event("unsent"))

    asyncio.run(submit())
    publisher._discard()
    assert publisher.dropped == 1
    assert "closed with records still queued" in caplog.text


def test_submitting_without_a_loop_is_counted(caplog: pytest.LogCaptureFixture) -> None:
    publisher = AsyncBackgroundPublisher(async_client(Server()))
    publisher.submit(event("nowhere"))
    assert publisher.dropped == 1
    assert "no running event loop" in caplog.text


@pytest.mark.parametrize("mode", ["background", "sync"])
def test_async_client_ships_logs_from_a_plain_thread(mode: Any) -> None:
    server = Server()
    with respx.mock() as router:
        router.route().mock(side_effect=server)
        owner = AsyncAxonPush(base_url=BASE, api_key="ak_synthetic", max_retries=0)
        handler = AxonPushLoggingHandler(client=owner, channel_id="ch", mode=mode)
        logger = logging.getLogger("axon-async-test")
        logger.addHandler(handler)
        try:
            with owner.with_context(
                workspace_id="ws", environment="dev", subjects={"user": "alice"}
            ):
                logger.warning("hello")
            handler.flush()
        finally:
            logger.removeHandler(handler)
            handler.close()
    ((_, body, environment),) = server.requests
    assert body["metadata"]["user.id"] == "alice"
    assert environment == "dev"


def test_async_client_exports_every_span() -> None:
    pytest.importorskip("opentelemetry.sdk")
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import BatchSpanProcessor

    from axonpush.integrations.otel import AxonPushSpanExporter

    from .conftest import FakeAsyncClient

    server = Server()
    with respx.mock() as router:
        router.route().mock(side_effect=server)
        exporter = AxonPushSpanExporter(
            client=AsyncAxonPush(base_url=BASE, api_key="ak_synthetic", max_retries=0),
            channel_id="ch",
        )
        provider = TracerProvider()
        provider.add_span_processor(BatchSpanProcessor(exporter))
        for i in range(5):
            with provider.get_tracer("t").start_as_current_span(f"span-{i}"):
                pass
        provider.force_flush()
        assert exporter.force_flush(5000) is True
        provider.shutdown()
    assert sorted(server.names) == [f"span-{i}" for i in range(5)]
    with pytest.raises(TypeError, match="async client"):
        AxonPushSpanExporter(client=FakeAsyncClient(), channel_id="ch")  # type: ignore[arg-type]


def test_leaving_the_client_block_delivers_what_is_queued() -> None:
    server = Server()
    with client(server) as c:
        logger = logging.Logger("app")
        handler = AxonPushLoggingHandler(client=c, channel_id="ch")
        logger.addHandler(handler)
        publisher = BackgroundPublisher(c)
        for i in range(5):
            logger.warning("record %d", i)
            publisher.submit(event(i))
    assert sum(server.sizes) == 10
    assert publisher.dropped == 0
    assert handler._publisher is not None and handler._publisher.dropped == 0


def test_closing_the_client_owned_connection_happens_after_the_drain() -> None:
    server = Server()
    with respx.mock() as router:
        router.route().mock(side_effect=server)
        with AxonPush(base_url=BASE, api_key="ak_synthetic") as c:
            publisher = BackgroundPublisher(c)
            publisher.submit(event("last"))
        assert server.names == ["last"]
        assert c._client.get_httpx_client().is_closed


def test_closing_the_client_shares_one_budget_and_counts_the_rest() -> None:
    release = threading.Event()

    def hang(path: str, body: dict[str, Any], request: httpx.Request) -> httpx.Response:
        release.wait(10)
        return accept(path, body, request)

    c = client(Server(hang))
    publishers = [BackgroundPublisher(c, shutdown_timeout=0.4) for _ in range(3)]
    try:
        for publisher in publishers:
            for i in range(60):
                publisher.submit(event(i))
        started = time.monotonic()
        c.close()
        assert time.monotonic() - started < 1.0
        assert [publisher.dropped for publisher in publishers] == [10, 10, 10]
    finally:
        release.set()


def test_records_after_the_client_closed_are_counted_and_logged(
    caplog: pytest.LogCaptureFixture,
) -> None:
    with client(Server()) as c:
        publisher = BackgroundPublisher(c)
    publisher.submit(event("late"))
    assert publisher.dropped == 1
    assert any("was closed with its client" in r.getMessage() for r in caplog.records)


async def test_leaving_the_async_client_block_delivers_what_is_queued(
    caplog: pytest.LogCaptureFixture,
) -> None:
    server = Server()
    with respx.mock() as router:
        router.route().mock(side_effect=server)
        async with AsyncAxonPush(base_url=BASE, api_key="ak_synthetic") as c:
            publishers = [AsyncBackgroundPublisher(c) for _ in range(2)]
            for publisher in publishers:
                for i in range(5):
                    publisher.submit(event(i))
        assert sum(server.sizes) == 10
        assert [publisher.dropped for publisher in publishers] == [0, 0]
        assert c._client is None
    publishers[0].submit(event("late"))
    assert publishers[0].dropped == 1
    assert any("was closed with its client" in r.getMessage() for r in caplog.records)


async def test_closing_the_async_client_during_an_outage_stays_in_budget(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(_publisher, "DEFAULT_SHUTDOWN_TIMEOUT_S", 0.3)

    async def hang(request: httpx.Request) -> httpx.Response:
        await asyncio.sleep(10)
        raise AssertionError

    transport = httpx.MockTransport(hang)
    c = AsyncAxonPush(
        base_url=BASE, api_key="ak_synthetic", http_client=httpx.AsyncClient(transport=transport)
    )
    publishers = [AsyncBackgroundPublisher(c) for _ in range(3)]
    for publisher in publishers:
        publisher.submit(event("stuck"))
    started = time.monotonic()
    await c.close()
    assert time.monotonic() - started < 0.9
    assert [publisher.dropped for publisher in publishers] == [1, 1, 1]


def test_an_async_client_closes_after_its_publisher_ran_on_another_loop() -> None:
    server = Server()
    c = AsyncAxonPush(
        base_url=BASE,
        api_key="ak_synthetic",
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(server)),
    )
    publisher = AsyncBackgroundPublisher(c)

    async def send() -> None:
        publisher.submit(event("first"))
        assert await publisher.flush()

    loop = asyncio.new_event_loop()
    try:
        loop.run_until_complete(send())
        asyncio.run(c.close())
        assert server.names == ["first"]
    finally:
        for task in asyncio.all_tasks(loop):
            task.cancel()
            loop.run_until_complete(asyncio.gather(task, return_exceptions=True))
        loop.close()
