"""An outage is retried within a bound, never raises, and every lost item is counted once."""

from __future__ import annotations

import logging
import os
import sys
import threading
import time
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

import httpx
import pytest

pytest.importorskip("opentelemetry.exporter.otlp.proto.http.trace_exporter")

from opentelemetry.sdk.trace import TracerProvider  # noqa: E402

import axonpush.telemetry.core as core  # noqa: E402
from axonpush import AxonPush  # noqa: E402
from axonpush._failures import LossLog, _log_publish_failure, _publish_losses  # noqa: E402
from axonpush.exceptions import ServerError  # noqa: E402
from axonpush.integrations._publisher import BackgroundPublisher  # noqa: E402
from axonpush.integrations.otel import AxonPushSpanExporter  # noqa: E402

EDGE_PAGE = b"<html>error code: 1033</html>"


class Collector:
    """Answers with the given codes in turn and repeats the last one."""

    def __init__(self) -> None:
        self.codes = [200]
        self.requests = 0
        collector = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self) -> None:  # noqa: N802
                self.rfile.read(int(self.headers.get("Content-Length", "0")))
                codes = collector.codes
                code = codes[min(collector.requests, len(codes) - 1)]
                collector.requests += 1
                body = b"" if code == 200 else EDGE_PAGE
                self.send_response(code)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args: Any) -> None:
                return

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()


@pytest.fixture()
def collector() -> Iterator[Collector]:
    instance = Collector()
    yield instance
    instance.server.shutdown()
    instance.server.server_close()


@pytest.fixture()
def configure(collector: Collector) -> Iterator[Any]:
    handles = []

    def _configure(**options: Any) -> tuple[Any, Any]:
        provider = TracerProvider(shutdown_on_exit=False)
        options.setdefault("schedule_delay_millis", 60_000)
        handle = core.configure_telemetry(
            base_url=collector.url, api_key="ak_x", tracer_provider=provider, **options
        )
        handles.append(handle)
        return handle, provider.get_tracer("t")

    yield _configure
    for handle in handles:
        handle.shutdown()


def spans(tracer: Any, count: int) -> None:
    for i in range(count):
        tracer.start_span(f"s{i}").end()


def lines(caplog: pytest.LogCaptureFixture, text: str) -> list[str]:
    # Clients that other tests left behind can log to a child logger at any time.
    return [
        r.getMessage()
        for r in caplog.records
        if r.name != "axonpush.publisher" and text in r.getMessage()
    ]


@pytest.mark.parametrize("code", [500, 502, 520, 525, 530])
def test_spans_survive_a_short_5xx_outage(collector: Collector, configure: Any, code: int) -> None:
    collector.codes = [code, 200]
    handle, tracer = configure()
    spans(tracer, 3)
    assert handle.flush(8000) is True
    assert collector.requests == 2
    assert handle.dropped == 0


def test_retries_are_bounded_and_lost_spans_are_counted_in_one_line(
    collector: Collector, configure: Any, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    collector.codes = [530]
    handle, tracer = configure(timeout=2)
    spans(tracer, 7)
    started = time.monotonic()
    assert handle.flush(8000) is False
    assert time.monotonic() - started < 5
    assert 1 < collector.requests <= 4
    assert handle.dropped == 7
    [line] = lines(caplog, "lost")
    assert "HTTP 530" in line and "7 spans lost" in line
    assert not lines(caplog, "Failed to export")
    assert not lines(caplog, "Transient error")


def test_later_losses_are_added_up_and_reported_at_shutdown(
    collector: Collector, configure: Any, caplog: pytest.LogCaptureFixture
) -> None:
    collector.codes = [401]
    handle, tracer = configure()
    for count in (2, 3, 4):
        spans(tracer, count)
        assert handle.flush(8000) is False
    assert collector.requests == 3
    assert ["2 spans lost" in line for line in lines(caplog, "lost")] == [True]
    handle.shutdown()
    assert "7 spans lost" in lines(caplog, "lost")[1]
    assert {r.levelno for r in caplog.records if "lost" in r.getMessage()} == {logging.ERROR}
    assert handle.dropped == 9


def test_spans_dropped_by_a_full_queue_are_counted(
    configure: Any, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    blocked, release = threading.Event(), threading.Event()

    def export(self: Any, batch: Any) -> Any:
        blocked.set()
        release.wait(20)
        return core.SpanExportResult.SUCCESS

    monkeypatch.setattr(core.OTLPSpanExporter, "export", export)
    handle, tracer = configure(max_queue_size=10, max_export_batch_size=5)
    spans(tracer, 5)
    assert blocked.wait(5)
    spans(tracer, 25)
    assert handle.dropped == 15
    release.set()
    assert handle.flush(5000) is True
    assert handle.dropped == 15
    assert lines(caplog, "queue full (capacity=10)")


def test_every_span_from_many_threads_is_either_exported_or_counted(
    configure: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    received: list[int] = []

    def export(self: Any, batch: Any) -> Any:
        time.sleep(0.0005)
        received.append(len(batch))
        return core.SpanExportResult.SUCCESS

    monkeypatch.setattr(core.OTLPSpanExporter, "export", export)
    handle, tracer = configure(max_queue_size=64, max_export_batch_size=64)
    interval = sys.getswitchinterval()
    sys.setswitchinterval(1e-5)
    try:
        threads = [threading.Thread(target=spans, args=(tracer, 1000)) for _ in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(30)
        handle.shutdown()
    finally:
        sys.setswitchinterval(interval)
    assert handle.dropped > 0
    assert sum(received) + handle.dropped == 8000


def test_a_full_queue_is_exported_even_if_the_wake_up_was_missed(
    collector: Collector, configure: Any
) -> None:
    handle, tracer = configure(max_queue_size=5, max_export_batch_size=5)
    awaken = handle._processor._batch_processor._worker_awaken
    awaken.set = lambda: None
    spans(tracer, 5)
    time.sleep(0.2)
    assert collector.requests == 0
    spans(tracer, 1)
    deadline = time.monotonic() + 5
    while not collector.requests and time.monotonic() < deadline:
        time.sleep(0.01)
    del awaken.set
    assert collector.requests == 1
    assert handle.dropped == 1


def test_spans_ended_during_shutdown_are_counted(
    configure: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    received: list[int] = []

    def export(self: Any, batch: Any) -> Any:
        received.append(len(batch))
        return core.SpanExportResult.SUCCESS

    monkeypatch.setattr(core.OTLPSpanExporter, "export", export)
    handle, tracer = configure(max_queue_size=20_000, max_export_batch_size=50)
    threads = [threading.Thread(target=spans, args=(tracer, 1000)) for _ in range(4)]
    for thread in threads:
        thread.start()
    deadline = time.monotonic() + 20
    while sum(received) < 200 and time.monotonic() < deadline:
        time.sleep(0.001)
    handle.shutdown()
    for thread in threads:
        thread.join(30)
    assert sum(received) + handle.dropped == 4000


def test_a_batch_that_cannot_be_sent_says_why(
    collector: Collector, configure: Any, caplog: pytest.LogCaptureFixture
) -> None:
    handle, tracer = configure()
    handle._processor._delivery._exporter._max_request_size = 1000
    for size in (2000, 3000):
        tracer.start_span("big", attributes={"pad": "x" * size}).end()
        assert handle.flush(8000) is False
    handle.shutdown()
    assert collector.requests == 0
    assert handle.dropped == 2
    first, second = lines(caplog, "lost")
    assert "exceeds max_request_size 1000 bytes. 1 span lost" in first
    assert "exceeds max_request_size 1000 bytes. 1 span lost" in second


def test_a_batch_that_cannot_be_encoded_says_why(
    configure: Any, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    def encode(batch: Any) -> Any:
        raise ValueError("bad attribute")

    monkeypatch.setattr(f"{core.OTLPSpanExporter.__module__}.encode_spans", encode)
    handle, tracer = configure()
    spans(tracer, 2)
    assert handle.flush(8000) is False
    [line] = lines(caplog, "lost")
    assert "bad attribute. 2 spans lost" in line


def test_unsent_spans_are_counted_once_when_shutdown_runs_out_of_time(
    configure: Any, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    blocked, release = threading.Event(), threading.Event()

    def export(self: Any, batch: Any) -> Any:
        blocked.set()
        release.wait(20)
        return core.SpanExportResult.FAILURE

    monkeypatch.setattr(core.OTLPSpanExporter, "export", export)
    monkeypatch.setattr(core, "_SHUTDOWN_TIMEOUT_S", 0.2)
    handle, tracer = configure(max_queue_size=20, max_export_batch_size=5)
    spans(tracer, 5)
    assert blocked.wait(5)
    spans(tracer, 3)
    handle.shutdown()
    assert handle.dropped == 8
    assert "8 spans lost" in lines(caplog, "stopped before every span")[0]
    release.set()
    time.sleep(0.2)
    assert handle.dropped == 8
    spans(tracer, 2)
    assert handle.dropped == 10


def test_an_exporter_that_raises_does_not_reach_the_caller(
    configure: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    def export(self: Any, batch: Any) -> Any:
        raise RuntimeError("boom")

    monkeypatch.setattr(core.OTLPSpanExporter, "export", export)
    handle, tracer = configure()
    spans(tracer, 4)
    assert handle.flush(5000) is False
    assert handle.dropped == 4


def test_content_that_cannot_be_encoded_does_not_raise(configure: Any) -> None:
    _, tracer = configure()
    loop: list[Any] = []
    loop.append(loop)
    with tracer.start_as_current_span("s") as span:
        core.record_genai_content(span, input_messages=loop, output_messages="kept")
        core.record_genai_content(span, tool_call_arguments={("a", "b"): 1})
    assert span.attributes["gen_ai.output.messages"] == "kept"


def test_one_bad_span_does_not_lose_the_rest_of_the_batch(
    caplog: pytest.LogCaptureFixture, monkeypatch: pytest.MonkeyPatch
) -> None:
    sent: list[str] = []
    with AxonPush(api_key="ak_x", base_url="http://x.test") as client:
        exporter = AxonPushSpanExporter(client=client, channel_id="ch", mode="sync")

        def export_one(span: Any) -> None:
            if span == "bad":
                raise RuntimeError("boom")
            sent.append(span)

        monkeypatch.setattr(exporter, "_export_one", export_one)
        result = exporter.export(["a", "bad", "b"])  # type: ignore[list-item]
    assert result is core.SpanExportResult.FAILURE
    assert sent == ["a", "b"]
    assert "1 record lost" in caplog.text


def publisher(answer: Any, **options: Any) -> BackgroundPublisher:
    http = httpx.Client(transport=httpx.MockTransport(answer))
    client = AxonPush(api_key="ak_x", base_url="http://x.test", http_client=http, **options)
    return BackgroundPublisher(client)


@pytest.mark.parametrize("code", [500, 520, 530])
def test_events_survive_a_short_5xx_outage(code: int) -> None:
    calls: list[int] = []

    def answer(request: httpx.Request) -> httpx.Response:
        calls.append(1)
        return httpx.Response(code, content=EDGE_PAGE) if len(calls) == 1 else httpx.Response(204)

    pub = publisher(answer, max_retries=2)
    pub.submit({"identifier": "e", "payload": {}, "channel_id": "ch"})
    assert pub.flush()
    assert (len(calls), pub.dropped) == (2, 0)
    pub.close()


def test_the_line_covers_the_time_of_the_lost_events(caplog: pytest.LogCaptureFixture) -> None:
    pub = publisher(lambda _: httpx.Response(530, content=EDGE_PAGE), max_retries=1)
    for second in (0, 90):
        pub.submit(
            {
                "identifier": "e",
                "payload": {"timeUnixNano": str((1_700_000_000 + second) * 10**9)},
                "channel_id": "ch",
            }
        )
    assert pub.flush()
    [line] = lines(caplog, "lost")
    assert "2 records lost between 2023-11-14T22:13:20Z and 2023-11-14T22:14:50Z" in line
    pub.close()


def test_a_rejected_submit_is_counted_instead_of_raised(caplog: pytest.LogCaptureFixture) -> None:
    pub = publisher(lambda _: httpx.Response(204))
    client = pub._owner
    with client.with_context(workspace_id="ws", environment="prod"):
        pub.submit({"identifier": "e", "payload": {}, "channel_id": "ch", "environment": "dev"})
    assert pub.dropped == 1
    assert "1 record lost" in caplog.text
    pub.close()


def test_losses_within_an_interval_share_one_line(caplog: pytest.LogCaptureFixture) -> None:
    log = LossLog(logging.getLogger("axonpush"), "span", 0.3)
    log.add("down", "export failed", 1, first=100.0)
    log.add("down", "export failed", 512, first=200.0, last=260.0)
    log.add("down", "export failed", 88, first=150.0, last=300.0)
    assert len(caplog.records) == 1
    deadline = time.monotonic() + 5
    while len(caplog.records) < 2 and time.monotonic() < deadline:
        time.sleep(0.02)
    assert [r.getMessage() for r in caplog.records] == [
        "export failed. 1 span lost at 1970-01-01T00:01:40Z",
        "export failed. 600 spans lost between 1970-01-01T00:02:30Z and 1970-01-01T00:05:00Z",
    ]
    assert log.total == 601
    log.report()
    assert len(caplog.records) == 2


def test_lines_for_one_cause_are_never_closer_than_the_interval(
    caplog: pytest.LogCaptureFixture,
) -> None:
    log = LossLog(logging.getLogger("axonpush"), "span", 0.6)
    started = time.monotonic()
    for at in (0, 0.5, 0.62, 0.7, 0.8, 1.3):
        time.sleep(max(0.0, started + at - time.monotonic()))
        log.add("down", "export failed")
    time.sleep(1.0)
    times = [record.created for record in caplog.records]
    assert len(times) in (3, 4)
    assert all(later - earlier > 0.55 for earlier, later in zip(times, times[1:]))
    assert sum(int(r.getMessage().split(". ")[1].split()[0]) for r in caplog.records) == 6


def test_each_cause_keeps_its_own_interval(caplog: pytest.LogCaptureFixture) -> None:
    log = LossLog(logging.getLogger("axonpush"), "span", 0.6)
    log.add("a", "a failed")
    time.sleep(0.3)
    log.add("b", "b failed")
    log.add("b", "b failed")
    log.add("a", "a failed")
    time.sleep(1.0)
    messages = [(r.getMessage()[0], r.created) for r in caplog.records]
    assert [cause for cause, _ in messages] == ["a", "b", "a", "b"]
    assert 0.55 < messages[2][1] - messages[0][1] < 0.8
    assert 0.55 < messages[3][1] - messages[1][1] < 0.8


def test_observation_batches_count_every_observation(caplog: pytest.LogCaptureFixture) -> None:
    http = httpx.Client(transport=httpx.MockTransport(lambda _: httpx.Response(530)))
    with AxonPush(
        api_key="ak_x", base_url="http://x.test", http_client=http, max_retries=0
    ) as client:
        assert client.observe_many("ws", [{"event": "a"}, {"event": "b"}]) is None
    assert "2 records lost" in caplog.text


@pytest.mark.skipif(sys.platform == "win32", reason="fork unsupported on Windows")
def test_a_forked_child_does_not_report_the_losses_of_its_parent() -> None:
    _log_publish_failure(ServerError("down", status_code=530))
    _log_publish_failure(ServerError("down", status_code=530), 5)
    pid = os.fork()
    if pid == 0:
        os._exit(1 if _publish_losses.total or _publish_losses._pending else 0)
    assert os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]) == 0
    assert _publish_losses.total == 6
