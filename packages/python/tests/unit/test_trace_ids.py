from axonpush._tracing import TraceContext


def test_new_trace_id_is_w3c_hex():
    trace_id = TraceContext().trace_id
    assert len(trace_id) == 32
    int(trace_id, 16)


def test_new_trace_id_follows_the_active_otel_span():
    from opentelemetry.sdk.trace import TracerProvider

    tracer = TracerProvider().get_tracer("test")
    with tracer.start_as_current_span("run") as span:
        expected = format(span.get_span_context().trace_id, "032x")
        assert TraceContext().trace_id == expected
