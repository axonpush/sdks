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


def test_published_event_nests_under_the_active_otel_span():
    from opentelemetry.sdk.trace import TracerProvider

    from axonpush.resources.events import _build_event_body

    tracer = TracerProvider().get_tracer("test")
    args = dict(
        identifier="e",
        payload={},
        channel_id="c",
        agent_id=None,
        span_id=None,
        parent_span_id=None,
        dedup_key=None,
        event_type=None,
        metadata=None,
        prompt_id=None,
        prompt_version_id=None,
    )
    with tracer.start_as_current_span("run") as span:
        ctx = span.get_span_context()
        body = _build_event_body(trace_id=None, **args)
        assert body.trace_id == format(ctx.trace_id, "032x")
        assert body.parent_span_id == format(ctx.span_id, "016x")
        explicit = _build_event_body(trace_id="a" * 32, **args)
        assert explicit.trace_id == "a" * 32
        assert explicit.parent_span_id != format(ctx.span_id, "016x")
