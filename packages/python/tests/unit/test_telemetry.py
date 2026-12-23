"""Unit tests for the OTel-native ``axonpush.telemetry`` module."""

from __future__ import annotations

import json
import socket
import subprocess
import sys
import threading
import time

import pytest

pytest.importorskip("opentelemetry.sdk.trace")
pytest.importorskip("opentelemetry.exporter.otlp.proto.http.trace_exporter")

from opentelemetry.sdk.trace import TracerProvider  # noqa: E402
from opentelemetry.sdk.trace.export import (  # noqa: E402
    BatchSpanProcessor,
    SimpleSpanProcessor,
    SpanExportResult,
)
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (  # noqa: E402
    InMemorySpanExporter,
)

from axonpush import AxonPush  # noqa: E402
import axonpush.telemetry.core as telemetry  # noqa: E402
from axonpush.telemetry import (  # noqa: E402
    configure_telemetry,
    genai_span,
    record_genai_content,
    record_genai_response,
)


@pytest.fixture(autouse=True)
def _reset_installed(monkeypatch):
    # These are unit tests of attributes and configuration. Keep every installed
    # processor offline and shut it down before restoring the exporter method.
    processors = []
    original = telemetry._install_processor

    def install(*args, **kwargs):
        processor = original(*args, **kwargs)
        processors.append(processor)
        return processor

    monkeypatch.setattr(telemetry, "_install_processor", install)
    monkeypatch.setattr(
        telemetry.OTLPSpanExporter, "export", lambda *args: SpanExportResult.SUCCESS
    )
    telemetry._INSTALLED.clear()
    yield
    for processor in processors:
        processor.shutdown()
    telemetry._INSTALLED.clear()


@pytest.fixture()
def recording_provider():
    """A provider + in-memory exporter to read spans back out."""
    provider = TracerProvider()
    exporter = InMemorySpanExporter()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    return provider, exporter


def test_configure_uses_supplied_provider():
    provider = TracerProvider()
    handle = configure_telemetry(
        base_url="https://api.example.com",
        api_key="ak_test",
        channel_id="ch_1",
        tracer_provider=provider,
    )
    assert handle._provider is provider
    assert handle._owns_provider is False
    assert handle.tracer("x") is not None


@pytest.fixture()
def exporter_options(monkeypatch):
    options = {}
    original = telemetry.OTLPSpanExporter

    def exporter(**kwargs):
        options.update(kwargs)
        return original(**kwargs)

    monkeypatch.setattr(telemetry, "OTLPSpanExporter", exporter)
    return options


def test_endpoint_and_headers_from_args(exporter_options):
    provider = TracerProvider()
    configure_telemetry(
        base_url="https://api.example.com/",
        api_key="ak_secret",
        channel_id="ch_42",
        tracer_provider=provider,
    )
    assert exporter_options["endpoint"] == "https://api.example.com/v1/traces"
    headers = exporter_options["headers"]
    assert headers["X-API-Key"] == "ak_secret"
    assert headers["X-Axonpush-Channel"] == "ch_42"


def test_env_resolution(monkeypatch, exporter_options):
    monkeypatch.setenv("AXONPUSH_BASE_URL", "https://env.example.com")
    monkeypatch.setenv("AXONPUSH_API_KEY", "ak_env")
    monkeypatch.setenv("AXONPUSH_CHANNEL_ID", "ch_env")
    provider = TracerProvider()
    configure_telemetry(tracer_provider=provider)
    assert exporter_options["endpoint"] == "https://env.example.com/v1/traces"
    headers = exporter_options["headers"]
    assert headers["X-API-Key"] == "ak_env"
    assert headers["X-Axonpush-Channel"] == "ch_env"


def test_idempotent_processor_install():
    provider = TracerProvider()
    before = len(provider._active_span_processor._span_processors)
    configure_telemetry(
        base_url="https://api.example.com",
        api_key="ak",
        channel_id="ch",
        tracer_provider=provider,
    )
    configure_telemetry(
        base_url="https://api.example.com",
        api_key="ak",
        channel_id="ch",
        tracer_provider=provider,
    )
    after = len(provider._active_span_processor._span_processors)
    assert after == before + 1


def _configure(provider, **overrides):
    options = {"base_url": "https://a.co", "api_key": "ak", "channel_id": "ch"}
    return configure_telemetry(tracer_provider=provider, **{**options, **overrides})


def _span(provider):
    with provider.get_tracer("t").start_as_current_span("s"):
        pass


def test_second_configure_returns_the_installed_processor(monkeypatch):
    exported = []

    def export(self, spans):
        exported.extend(spans)
        return SpanExportResult.SUCCESS

    monkeypatch.setattr(telemetry.OTLPSpanExporter, "export", export)
    provider = TracerProvider()
    first, second = _configure(provider), _configure(provider)
    assert second._processor is first._processor
    _span(provider)
    assert second.flush() is True
    assert len(exported) == 1


def test_configure_after_shutdown_installs_a_live_processor():
    provider = TracerProvider()
    first = _configure(provider)
    first.shutdown()
    first.shutdown()
    assert first.flush() is False
    second = _configure(provider)
    assert second._processor is not first._processor
    assert second.flush() is True


def test_public_tokens_use_their_own_header(exporter_options):
    _configure(TracerProvider(), api_key="pt_synthetic")
    assert exporter_options["headers"]["X-Public-Token"] == "pt_synthetic"
    assert "X-API-Key" not in exporter_options["headers"]


def test_environment_is_sent_for_an_existing_provider(monkeypatch, exporter_options):
    _configure(TracerProvider(), environment="staging")
    assert exporter_options["headers"]["X-Axonpush-Environment"] == "staging"
    monkeypatch.setenv("AXONPUSH_ENVIRONMENT", "from-env")
    _configure(TracerProvider())
    assert exporter_options["headers"]["X-Axonpush-Environment"] == "from-env"
    client = AxonPush(api_key="ak", base_url="https://a.co", environment="from-client")
    _configure(TracerProvider(), client=client)
    assert exporter_options["headers"]["X-Axonpush-Environment"] == "from-client"


def test_timeout_and_batch_settings_reach_the_exporter(monkeypatch, exporter_options):
    seen = {}
    original = BatchSpanProcessor.__init__

    def init(self, exporter, **options):
        seen.update(options)
        original(self, exporter, **options)

    monkeypatch.setattr(BatchSpanProcessor, "__init__", init)
    _configure(
        TracerProvider(),
        timeout=3,
        max_queue_size=64,
        max_export_batch_size=8,
        schedule_delay_millis=250,
    )
    assert exporter_options["timeout"] == 3
    assert seen == {"max_queue_size": 64, "max_export_batch_size": 8, "schedule_delay_millis": 250}


def test_flush_reports_a_failed_export(monkeypatch):
    monkeypatch.setattr(
        telemetry.OTLPSpanExporter, "export", lambda *args: SpanExportResult.FAILURE
    )
    provider = TracerProvider()
    handle = _configure(provider)
    _span(provider)
    assert handle.flush() is False
    assert handle.flush() is True


def test_flush_and_shutdown_keep_to_their_budget(monkeypatch):
    release = threading.Event()

    def export(self, spans):
        release.wait(20)
        return SpanExportResult.SUCCESS

    monkeypatch.setattr(telemetry.OTLPSpanExporter, "export", export)
    monkeypatch.setattr(telemetry, "_SHUTDOWN_TIMEOUT_S", 0.2)
    provider = TracerProvider()
    handle = _configure(provider)
    _span(provider)
    started = time.monotonic()
    assert handle.flush(200) is False
    handle.shutdown()
    assert time.monotonic() - started < 2
    release.set()


def test_exit_is_bounded_when_the_collector_hangs():
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen(8)
        code = f"""
import time
import axonpush.telemetry.core as core
core._SHUTDOWN_TIMEOUT_S = 0.5
handle = core.configure_telemetry(
    base_url="http://127.0.0.1:{listener.getsockname()[1]}", api_key="ak_x", channel_id="ch"
)
with handle.tracer().start_as_current_span("s"):
    pass
print(time.time())
"""
        done = subprocess.run(
            [sys.executable, "-c", code], capture_output=True, text=True, timeout=60, check=True
        )
        assert time.time() - float(done.stdout) < 4


def test_attaches_to_existing_global_provider(monkeypatch):
    from opentelemetry import trace as trace_api

    real = TracerProvider()
    monkeypatch.setattr(trace_api, "get_tracer_provider", lambda: real)
    handle = configure_telemetry(base_url="https://a.co", api_key="ak", channel_id="ch")
    assert handle._provider is real
    assert handle._owns_provider is False


def test_genai_span_attributes(recording_provider):
    provider, exporter = recording_provider
    tracer = provider.get_tracer("t")
    with genai_span(tracer, operation="chat", request_model="gpt-4o", system="openai") as span:
        record_genai_response(
            span,
            response_model="gpt-4o-2024",
            finish_reasons=["stop"],
            input_tokens=10,
            output_tokens=20,
            reasoning_tokens=5,
            cache_read_tokens=3,
        )
    spans = exporter.get_finished_spans()
    assert len(spans) == 1
    s = spans[0]
    assert s.name == "chat gpt-4o"
    attrs = dict(s.attributes)
    assert attrs["gen_ai.operation.name"] == "chat"
    assert attrs["gen_ai.request.model"] == "gpt-4o"
    assert attrs["gen_ai.system"] == "openai"
    assert attrs["gen_ai.provider.name"] == "openai"
    assert attrs["gen_ai.response.model"] == "gpt-4o-2024"
    assert attrs["gen_ai.response.finish_reasons"] == ("stop",)
    assert attrs["gen_ai.usage.input_tokens"] == 10
    assert attrs["gen_ai.usage.output_tokens"] == 20
    assert attrs["gen_ai.usage.reasoning.output_tokens"] == 5
    assert attrs["gen_ai.usage.cache_read.input_tokens"] == 3


def test_custom_span_name(recording_provider):
    provider, exporter = recording_provider
    tracer = provider.get_tracer("t")
    with genai_span(tracer, operation="chat", request_model="m", name="custom"):
        pass
    assert exporter.get_finished_spans()[0].name == "custom"


def test_content_is_recorded_in_full_as_semconv_attributes(recording_provider):
    provider, exporter = recording_provider
    tracer = provider.get_tracer("t")
    long_text = "x" * 10_000
    with genai_span(tracer, operation="chat", request_model="m") as span:
        record_genai_content(
            span,
            input_messages=[{"role": "user", "parts": [{"type": "text", "content": long_text}]}],
            output_messages="world",
            system_instructions=[{"type": "text", "content": "be brief"}],
            tool_definitions=[{"type": "function", "name": "lookup"}],
            tool_call_arguments={"city": "Leeds"},
            tool_call_result="sunny",
        )
    finished = exporter.get_finished_spans()[0]
    attrs = finished.attributes
    assert json.loads(attrs["gen_ai.input.messages"])[0]["parts"][0]["content"] == long_text
    assert attrs["gen_ai.output.messages"] == "world"
    assert json.loads(attrs["gen_ai.system_instructions"]) == [
        {"type": "text", "content": "be brief"}
    ]
    assert json.loads(attrs["gen_ai.tool.definitions"])[0]["name"] == "lookup"
    assert json.loads(attrs["gen_ai.tool.call.arguments"]) == {"city": "Leeds"}
    assert attrs["gen_ai.tool.call.result"] == "sunny"
    assert len(finished.events) == 0


def test_content_masks_credentials_only(recording_provider):
    provider, exporter = recording_provider
    tracer = provider.get_tracer("t")
    with genai_span(tracer, operation="chat", request_model="m") as span:
        record_genai_content(span, tool_call_arguments={"text": "hi", "api_key": "leak"})
    value = json.loads(exporter.get_finished_spans()[0].attributes["gen_ai.tool.call.arguments"])
    assert value == {"text": "hi", "api_key": "[REDACTED]"}


def test_content_redact_keys_from_handle(recording_provider):
    provider, exporter = recording_provider
    handle = configure_telemetry(
        base_url="https://a.co",
        api_key="ak",
        channel_id="ch",
        tracer_provider=provider,
        redact_keys=["customer_ref"],
    )
    tracer = provider.get_tracer("t")
    with genai_span(tracer, operation="chat", request_model="m") as span:
        record_genai_content(
            span, tool_call_arguments={"customer_ref": "c1", "q": "kept"}, handle=handle
        )
    value = json.loads(exporter.get_finished_spans()[0].attributes["gen_ai.tool.call.arguments"])
    assert value == {"customer_ref": "[REDACTED]", "q": "kept"}


def test_flush_and_shutdown():
    provider = TracerProvider()
    handle = configure_telemetry(
        base_url="https://a.co", api_key="ak", channel_id="ch", tracer_provider=provider
    )
    assert handle.flush(100) in (True, False)
    handle.shutdown()
