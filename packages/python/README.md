# axonpush

[![PyPI](https://img.shields.io/pypi/v/axonpush.svg)](https://pypi.org/project/axonpush/)

Python SDK for [axonpush](https://axonpush.xyz), AI agent tracing and LLM observability built on OpenTelemetry. Send OpenTelemetry traces from any agent and axonpush keeps every run whole: model calls, tool calls, hand-offs and cost in one trace, with the run's logs and errors linked to it. The same traces are what axonpush turns into de-identified training datasets you own, with lineage back to the source runs. When an agent claims it did something, outcome checks verify the claim against your system of record and alert on a mismatch.

This package covers sending traces (OpenTelemetry-native export, event publishing, and integrations for LangChain, LangGraph Deep Agents, OpenAI Agents SDK, Anthropic, CrewAI, stdlib `logging`, Loguru, structlog and Sentry), reading traces and errors back, and the outcome check runtime.

## Install

```bash
pip install axonpush                  # or: uv add axonpush
pip install axonpush[otel]            # OpenTelemetry export (configure_telemetry)
pip install axonpush[langchain]       # LangChain / LangGraph
pip install axonpush[deepagents]      # LangChain Deep Agents
pip install axonpush[openai-agents]   # OpenAI Agents SDK
pip install axonpush[anthropic]       # Anthropic
pip install axonpush[crewai]          # CrewAI
pip install axonpush[loguru]          # Loguru sink
pip install axonpush[structlog]       # structlog processor
pip install axonpush[sentry]          # Sentry SDK pointed at axonpush
pip install axonpush[rq]              # Redis Queue durable backend
pip install axonpush[all]             # everything above
```

## Quickstart: your first trace

Set an API key and the channel the trace should land in:

```bash
export AXONPUSH_API_KEY=ak_…
export AXONPUSH_CHANNEL_ID=…   # channel UUID
```

Then configure OpenTelemetry export once at startup and wrap your model calls in GenAI spans. Events you publish inside a span join that span's trace, so a tool call shows up in the same run as the model call around it.

```python
import os

from axonpush import AxonPush
from axonpush.telemetry import configure_telemetry, genai_span, record_genai_response

handle = configure_telemetry(service_name="support-agent", environment="production")
tracer = handle.tracer()

with AxonPush() as client:
    with tracer.start_as_current_span("invoke_agent support-agent"):
        with genai_span(tracer, operation="chat", request_model="gpt-4o", system="openai") as span:
            # ... call the model ...
            record_genai_response(span, response_model="gpt-4o", input_tokens=12, output_tokens=48)

        client.events.publish(
            "lookup_order",
            {"order_id": "o_42"},
            os.environ["AXONPUSH_CHANNEL_ID"],
            agent_name="support-agent",
            event_type="agent.tool_call.start",
        )

handle.flush()
```

Open the trace in the axonpush dashboard, or read it back with [`client.traces`](#reading-traces-and-errors). If you already use a framework, one of the [integrations](#integrations) records these spans and events for you.

## Tracing

### OpenTelemetry-native telemetry

`axonpush.telemetry` ships GenAI spans as real OTLP over HTTP to `${base}/v1/traces`, routed by the `X-Axonpush-Channel` header and authenticated by `X-API-Key` (`X-Public-Token` for a `pt_` token). Spans follow the OpenTelemetry GenAI semantic conventions (`gen_ai.*`), so they are portable to any OTLP backend, not just axonpush. This is the recommended way to send traces. It needs the `otel` extra (`pip install axonpush[otel]`).

`configure_telemetry()` reuses the application's own `TracerProvider` when one is already set globally (it never replaces it) and only creates one when the app does not own OpenTelemetry. You can also pass `tracer_provider=` explicitly. `base_url` and `api_key` resolve from arguments, then `AXONPUSH_BASE_URL` / `AXONPUSH_API_KEY`; `channel_id` resolves from the argument, then `AXONPUSH_CHANNEL_ID`. `environment` is sent with every export, so it also applies to a provider your app already set up. A second call for the same provider and destination returns a handle on the exporter that is already installed.

```python
from axonpush.telemetry import (
    configure_telemetry,
    genai_span,
    record_genai_response,
    record_genai_content,
)

# Reuses or creates a TracerProvider, attaches a batch OTLP/HTTP exporter,
# and stamps a Resource with service.name / deployment.environment.name / service.version.
handle = configure_telemetry(
    service_name="my-agent",
    environment="prod",
    service_version="1.4.0",
)
tracer = handle.tracer()

with genai_span(tracer, operation="chat", request_model="gpt-4o", system="openai") as span:
    # ... call the model ...
    record_genai_response(
        span,
        response_model="gpt-4o",
        input_tokens=12,
        output_tokens=48,
        reasoning_tokens=0,
        cache_read_tokens=0,
        cache_write_tokens=0,
    )
    record_genai_content(
        span,
        input_messages=[{"role": "user", "parts": [{"type": "text", "content": "…"}]}],
        output_messages=[{"role": "assistant", "parts": [{"type": "text", "content": "…"}]}],
        system_instructions=[{"type": "text", "content": "…"}],
        handle=handle,
    )

handle.flush()  # or handle.shutdown() on clean exit
```

`handle.flush(timeout_ms=2000)` never waits longer than its timeout. It returns `False` when time ran out or the server did not accept the spans. `shutdown()` waits at most 5 seconds. An export is retried with backoff on connection errors, 429 and every 5xx answer, within `timeout` (10 seconds by default). `handle.dropped` counts the spans that were not delivered, and the `axonpush` logger reports them once a minute with the time range they cover. Pass `timeout=` (seconds per export), `max_queue_size=`, `max_export_batch_size=` or `schedule_delay_millis=` to `configure_telemetry()` to change the OpenTelemetry defaults.

`genai_span` also takes `agent_name=`, recorded as `gen_ai.agent.name`. `record_genai_response` records usage as `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.usage.reasoning.output_tokens`, `gen_ai.usage.cache_read.input_tokens` and `gen_ai.usage.cache_creation.input_tokens`. `record_genai_content` sets `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions`, `gen_ai.tool.definitions`, `gen_ai.tool.call.arguments` and `gen_ai.tool.call.result` in full. Strings are kept as given and structured values are JSON-encoded.

Telemetry is always sent in full: there is no capture mode and no length limit. Only credentials are masked, with the same rules as the server: secret-named keys (`authorization`, `cookie`, `password`, `api_key`, `access_token`, `private_key` and similar, including dotted forms such as `http.request.header.authorization`), Bearer tokens, JWTs, `ak_` keys, PEM private keys and the values of secret query parameters such as `token` or `signature` (other parameters stay visible). Pass `redact_keys=[...]` (or set `AXONPUSH_REDACT_KEYS`) to mask further keys.

On serverless hosts (AWS Lambda and similar) the batch processor's `atexit` flush is unreliable because the container is frozen between invocations. `configure_telemetry()` logs a note when it detects one; call `handle.flush()` at the end of each invocation.

```python
def handler(event, context):
    with genai_span(handle.tracer(), operation="chat", request_model="gpt-4o") as span:
        ...
    handle.flush()  # block until buffered spans ship
```

### Publishing events

`client.events.publish(identifier, payload, channel_id, ...)` sends one event to a channel. Use it for tool calls, hand-offs and application events that are not already spans.

```python
from axonpush import AxonPush, EventType

# Reads AXONPUSH_API_KEY / AXONPUSH_TENANT_ID / AXONPUSH_BASE_URL from env
# when the kwargs are omitted.
with AxonPush() as client:
    ack = client.events.publish(
        "web_search",
        {"attributes": {"operation.kind": "search"}},
        channel_id="…channel uuid…",
        agent_name="researcher",
        event_type=EventType.AGENT_TOOL_CALL_START,
    )
    # The ack carries event_id and status.

    listing = client.events.search(channel_id="…channel uuid…", limit=20)
    if listing is not None:
        for ev in listing.events or []:
            print(ev.event_type, ev.operation_name)
```

`agent_name` is sent as `gen_ai.agent.name`, so the event is grouped under that agent; `agent_id` is a separate optional id. `publish` also takes `trace_id`, `span_id`, `parent_span_id`, `dedup_key`, `metadata`, `occurred_at` and a per-event `environment`. A failed publish is logged and returns `None` while `fail_open` is on (the default).

### Trace ids

Trace ids are W3C 32-hex. When you do not pass `trace_id`, `publish` uses the trace bound to the current context (`TraceContext`) if there is one. Otherwise it reuses the active OpenTelemetry span's trace id, so an event published inside a span joins that trace and nests under it (`parent_span_id` is the span's id). With neither, it mints a new trace id. To pin related events to one logical request yourself:

```python
from axonpush import get_or_create_trace

trace = get_or_create_trace()
client.events.publish(
    "step.start", {"step": 1},
    channel_id="…",
    trace_id=trace.trace_id,
    span_id=trace.next_span_id(),
)
```

`get_or_create_trace()` returns the trace bound to the current task or thread, creating one if there is none, so framework integrations propagate the trace automatically. Pass `trace_id=` to bind a specific trace for the rest of the current context.

### Integrations

| Library | Module | Class / function |
|---|---|---|
| LangChain | `axonpush.integrations.langchain` | `AxonPushCallbackHandler`, `AsyncAxonPushCallbackHandler` |
| LangGraph Deep Agents | `axonpush.integrations.deepagents` | `AxonPushDeepAgentHandler`, `AsyncAxonPushDeepAgentHandler` |
| OpenAI Agents SDK | `axonpush.integrations.openai_agents` | `AxonPushRunHooks` |
| Anthropic | `axonpush.integrations.anthropic` | `AxonPushAnthropicTracer` |
| CrewAI | `axonpush.integrations.crewai` | `AxonPushCrewCallbacks` |
| stdlib `logging` | `axonpush.integrations.logging_handler` | `AxonPushLoggingHandler` |
| Loguru | `axonpush.integrations.loguru` | `create_axonpush_loguru_sink` |
| structlog | `axonpush.integrations.structlog` | `axonpush_structlog_processor` |
| `print()` capture | `axonpush.integrations.print_capture` | `setup_print_capture` |
| OpenTelemetry (event model) | `axonpush.integrations.otel` | `AxonPushSpanExporter` |
| Sentry compat | `axonpush.integrations.sentry` | `install_sentry` |

The agent framework integrations send full input and output messages, system instructions, tool definitions, tool call arguments and results under the OpenTelemetry GenAI names, plus `gen_ai.usage.*` token counts. Log integrations emit OpenTelemetry-shaped payloads (`severityNumber`, `severityText`, `body`, `attributes`, `resource`), and records from the logging and structlog handlers carry the active span's trace and span ids, so they appear on that span in the trace view.

```python
import logging

from axonpush.integrations.logging_handler import AxonPushLoggingHandler

handler = AxonPushLoggingHandler(client=client, channel_id="…", service_name="support-agent")
logging.getLogger().addHandler(handler)
```

`install_sentry(public_token=..., channel_id=...)` points the Sentry SDK at axonpush. It takes a `pt_` public ingest token (or `AXONPUSH_PUBLIC_TOKEN`); the server refuses API keys for Sentry ingest.

One LangChain, LangGraph or Deep Agents handler can serve every request: each root run gets its own trace. A run started inside an OpenTelemetry span or a `with_context` block joins that trace. Pass `trace_id=` to the handler only when all its runs belong to one trace.

Closing the client, or leaving its `with` block, sends what its integrations have queued and then closes them, for at most 2 seconds by default. Records that arrive later are dropped, counted and logged, so close the client last.

The log handlers, `print()` capture and `AxonPushSpanExporter` accept `AsyncAxonPush` too. They send from their own thread, so they do not need a running event loop, and closing the client does not stop them. That thread opens its own connection from the client's settings, so it does not use a custom `http_client=`; give these integrations an `AxonPush` built with one if you need a proxy.

#### Publishing modes

Every integration accepts a `mode` parameter:

| Mode | Backend | Use case |
|---|---|---|
| `"background"` (default) | In-process bounded queue | Most apps |
| `"sync"` | Direct HTTP call | Tests, debugging |
| `"rq"` | [python-rq](https://python-rq.org/) | Durable delivery, serverless, high volume |

```python
from redis import Redis
from axonpush.integrations.langchain import AxonPushCallbackHandler

handler = AxonPushCallbackHandler(
    client, channel_id="…",
    mode="rq",
    rq_options={"redis_conn": Redis(), "queue_name": "axonpush"},
)
```

Then run `rq worker axonpush` somewhere.

The background queue sends up to 50 events, or whatever arrived within 200 ms, in one request to `/events/batch`. If the server can take only some of them now, only those are sent again. When the queue is full the oldest events are dropped.

Nothing is lost silently. Every event that does not reach the server is counted and logged on the `axonpush.publisher` logger. The first loss is logged at once, later ones are added up in one line per cause and interval with the time range they cover. `publisher.dropped` is the total and `publisher.failed` is the part the server refused or that ran out of retries.

`flush()` waits up to 5 seconds and returns whether the queue was emptied. Exit waits up to 2 seconds in total (`shutdown_timeout=` on each integration), then drops and reports the rest. Call `flush()` first if you need every event delivered.

The SDK keeps unsent telemetry in memory only, so an outage of more than a few seconds loses some. To keep OTLP traces and logs through hours, put an OpenTelemetry Collector with a disk queue next to your app: see [the guide](https://github.com/axonpush/sdks/blob/master/docs/outage-buffer/README.md). Set the channel and environment in the Collector then, because it does not pass on the ones given to `configure_telemetry`.

### Which should I use

`axonpush.telemetry` is the recommended way to send traces. The older event-model exporter (`axonpush.integrations.otel.AxonPushSpanExporter`, which maps spans to `/event` payloads) still works and is kept for compatibility: keep it if you already depend on channel fan-out on the events plane, otherwise use `axonpush.telemetry`. Traces from both land in the same trace views (`GET /traces`); the server reconciles them, so you can migrate call sites one at a time without a gap in your traces.

If a framework integration already records a call, do not also wrap that call with `genai_span` / `record_genai_*`. Pick one path per call so it is not recorded twice.

## Reading traces and errors

`client.traces` and `client.errors` read back what was ingested, with the same filters as the API. List filters such as `agent` or `model` take several values.

```python
listing = client.traces.list(agent=["support-agent"], errors_only=True, limit=20)
if listing is not None and listing.traces:
    first = listing.traces[0]
    detail = client.traces.get(first.trace_id)  # one page of spans; follow next_cursor when has_more
    print(first.trace_id, first.cost_usd, len(detail.spans or []) if detail else 0)

issues = client.errors.list(status="unresolved", q="timeout")
if issues:
    samples = client.errors.events(issues[0].fingerprint)
```

`traces.groups(by=...)` / `traces.group_members` group traces by agent, client, user or operation result. `errors.get` returns one issue and `errors.triage` resolves, ignores or assigns it. `client.analytics` covers overview, breakdowns, time series and latency.

## Dataset exports

Dataset exports turn chosen runs into de-identified training datasets you own, with lineage back to the source traces. They are built from the traces this SDK sends; the SDK itself does not wrap the dataset export API yet.

## Outcome checks

Outcome checks verify an agent's claimed result against the system of record and alert on a mismatch. A workflow contract declares what should have happened; your systems send the facts they observe; each case is evaluated against the contract.

### Workflow runtime

`WorkflowWorker` polls axonpush for workflow commands, runs your code, and posts a receipt for each one. It makes outbound requests only and requires HTTPS (or loopback HTTP for local development).

```python
import threading

from axonpush.workflow_worker import WorkflowWorker

worker = WorkflowWorker(
    base_url="https://api.axonpush.xyz",
    workspace="my-workspace",
    environment="production",
    api_key="ak_…",
    handler="send-refund",
)


def execute(action: dict) -> dict:
    # Perform the side effect, keyed by a stable identity such as
    # action["id"] or action["case_key"], and return its output.
    return {"refund_id": "re_123"}


def lookup(action: dict) -> dict:
    # Report whether the side effect already happened. Return a receipt
    # whose "result" is "found", "absent" or "unavailable".
    return {"result": "absent"}


stop = threading.Event()
worker.run(execute, lookup, stop=stop)  # blocks until stop.set()
```

`WorkflowWorker.from_env(handler)` reads `AXONPUSH_API_URL`, `AXONPUSH_WORKSPACE`, `AXONPUSH_ENVIRONMENT` and `AXONPUSH_API_KEY`. `run` retries transport errors and server errors, and closes the HTTP client when it returns.

How it behaves:

- **Idempotent side effects.** Give every side effect a stable identity so a repeated command cannot apply it twice.
- **Ambiguous execute failures.** If `execute` raises, the worker reports `ambiguous`. The side effect is not rerun blindly, because it may have partly or fully happened.
- **Lookup recovery.** axonpush then sends a lookup command, and the worker calls `lookup`, which reports `found`, `absent`, or `unavailable` (also reported if `lookup` raises).
- **Commit first.** Publish workflow facts and checkpoints only after the source transaction has committed.
- **Ready is not proven.** A ready deployment means it is configured. Evaluated cases are what prove outcomes.

### Local validation

Install with `python -m pip install axonpush==0.0.23`. In an empty directory,
create a starter contract and generate typed Python hooks. On Windows, Linux and
macOS (x64 or ARM64) the package includes the same native verifier used by the
server. Local authoring requires no API key or Go installation.

With your virtual environment active, run `axonpush workflow version`. To try a
booking scenario, run `axonpush workflow init --template booking-reschedule --out booking`
then `axonpush workflow action-test --file booking/workflow.yaml --fixture booking/review.json`.

```python
from axonpush import workflow

workflow.run("init", "--file", "workflow.yaml")
bundle = workflow.run("validate", "--file", "workflow.yaml")
print(bundle["semantic_hash"])
workflow.run("generate", "--file", "workflow.yaml", "--language", "python", "--out", "generated")
```

Commit the YAML and generated hooks. Use `test --file workflow.yaml --fixture case.json`
to evaluate evidence at a fixed clock, or `action-test` for an action scenario.
Use `AXONPUSH_WORKFLOW_BINARY` for an explicit CLI/compiler 0.1.1 executable.

## Workspace observations and profiles

Each workspace declares its own data dictionary and entities (usually drafted by
your coding agent over MCP). Your app then sends observations and profile traits.
Nothing is sent unless you call these methods.

```python
client = AxonPush(environment="production")

client.observe(
    workspace_id,
    "ticket.escalated",
    refs={"ticket": "t_42", "agent": "a_7"},
    attributes={"priority": "high", "queue": "billing"},
)

client.identify(workspace_id, "agent", "a_7", {"display_name": "Triage bot", "team": None})

# Same call as identify, for organisation-like entities.
client.group(workspace_id, "company", "c_1", {"name": "Acme"})
```

`observe` fills in `schema_version`, a UUID `source_event_id` and an ISO
`occurred_at` when you leave them out, plus the bound trace id when there is one.
`observe_many(workspace_id, [{"event": ...}, ...])` sends several in batches of
100. Attribute keys the workspace has not declared are dropped by the server and
listed in the report's `dropped`. `identify` merges traits; `None` deletes one.
Both log a failure and return `None` while `fail_open` is on (the default). `AsyncAxonPush` has the same methods.

The lower-level `workspaces`, `templates`, `observations` and `activity`
resources cover drafts, revisions and activity queries. See the
[shared operations contract](../../AGENT_OPERATIONS.md).

## Configuration

Every kwarg falls back to an `AXONPUSH_…` env var; constructor kwargs win.

```python
AxonPush(
    api_key="ak_…",        # AXONPUSH_API_KEY
    tenant_id="…",         # AXONPUSH_TENANT_ID (optional)
    base_url="https://api.axonpush.xyz",  # AXONPUSH_BASE_URL
    environment="prod",    # AXONPUSH_ENVIRONMENT
    timeout=30.0,          # AXONPUSH_TIMEOUT
    max_retries=3,         # AXONPUSH_MAX_RETRIES
    fail_open=True,        # AXONPUSH_FAIL_OPEN (default True)
    redact_keys=["customer_ref"],  # AXONPUSH_REDACT_KEYS (credentials are always masked)
)
```

`AXONPUSH_CHANNEL_ID` is read by `configure_telemetry()`; `events.publish` and the integrations take the channel as an argument.

`timeout` is the total invocation budget in seconds, including retries and response reading; `max_retries` counts additional attempts. Synchronous HTTP cancellation is cooperative at network/read checkpoints. See [transport behavior](../../docs/infrastructure-libraries.md) for retry eligibility and deadline details.

`fail_open=True` covers the calls that send telemetry: `events.publish`, `observations.accept`, `observe`, `observe_many`, `identify` and `group`. When one fails for any reason, including a rejected key, it is logged on the `axonpush.publisher` logger and returns `None`, so telemetry cannot break your app. Set `fail_open=False` to get the exception. Every other call always raises, including reads and `workflows.facts`, because an outcome check depends on its facts being stored. Caller cancellation is never suppressed, and contradictory arguments still raise `ValueError`.

Pass `http_client=` to use your own `httpx.Client` (or `httpx.AsyncClient` for `AsyncAxonPush`), for example to share a connection pool or set a proxy. The SDK adds its base URL, credentials and timeouts to each request and leaves closing the client to you.

### Async

`AsyncAxonPush` mirrors the sync client:

```python
import asyncio
from axonpush import AsyncAxonPush

async def main():
    async with AsyncAxonPush() as client:
        await client.events.publish(
            "web_search",
            {"attributes": {"operation.kind": "search"}},
            channel_id="…channel uuid…",
            agent_name="researcher",
            event_type="agent.tool_call.start",
        )

asyncio.run(main())
```

### Authentication

The SDK supports two ingest credentials:

| Credential | Header | Prefix | Use |
|---|---|---|---|
| API key | `x-axonpush-api-key` | `ak_` | Server-side ingestion and management according to the key’s scopes. |
| Public ingest token | `X-Public-Token` | `pt_` | Browser and untrusted clients. Publish-only, safe to ship in a frontend. |

```python
# Server-side: API key
client = AxonPush(api_key="ak_…")

# Untrusted / browser context: public ingest token
client = AxonPush(api_key="pt_…")
```

Both are passed via the `api_key` argument (or `AXONPUSH_API_KEY`); the SDK sends `ak_` values on `x-axonpush-api-key` and `pt_` values on `X-Public-Token`. The server also accepts `X-API-Key` for API keys, which is what the OTLP exporter in `axonpush.telemetry` sends.

### Customer identity and request context

Identify profiles separately from request attribution. Use Python `with_context` (TypeScript `withContext`, .NET `BeginContext`) after authentication to link customer subjects to observations, diagnostic events and workflow cases. Capture context before queued jobs and restore it in the worker. Generated workflow publishing helpers accept the same scope; the deterministic verifier is unchanged.

See the [customer attribution guide](https://docs.axonpush.xyz/customer-attribution) for sync/async examples, explicit business reference mappings, OpenTelemetry integration, background work and local validation.

## Errors

```python
from axonpush import (
    AxonPushError,            # base
    APIConnectionError,       # network / DNS / read timeout
    AuthenticationError,      # 401
    ForbiddenError,           # 403
    NotFoundError,            # 404
    ValidationError,          # 422 / code='validation_error'
    RateLimitError,           # 429, carries .retry_after
    ServerError,              # 5xx
    RetryableError,           # base of APIConnectionError, RateLimitError, ServerError
)
```

The API answers with RFC 9457 problem details, and the error message is its `detail` (or `title`) followed by each failing field, such as `validation failed: body.name: expected length >= 1`. `AxonPushError.errors` lists the field problems, each with `location` and `message`. Errors also expose `request_id`, `status_code`, `code` and `hint` when the response provides them.

`RetryableError` classifies transient failures; it does not make an operation safe to repeat. The Tenacity transport retries eligible reads and event/observation writes with stable identities, using jittered backoff and `Retry-After` within the invocation deadline. Other mutations run once. If your application retries a publish after the SDK call finishes, reuse its original deduplication key or observation identity.

## Resources

The client exposes Stripe-style resource accessors:

| Accessor | Methods |
|---|---|
| `client.events` | `publish`, `search` |
| `client.traces` | `list`, `get`, `groups`, `group_members` |
| `client.errors` | `list`, `get`, `events`, `triage` |
| `client.analytics` | `overview`, `breakdown`, `timeseries`, `heatmap`, `diff`, `dimensions`, `dimension_values`, `latency`, `ingestion_status` |
| `client.alerts` | `list`, `create`, `update`, `delete`, `occurrences` |
| `client.channels` | `list`, `get`, `create`, `update`, `delete` |
| `client.apps` | `list`, `get`, `create`, `update`, `delete` |
| `client.environments` | `list`, `create`, `update`, `delete`, `promote` |
| `client.webhooks` | `create_endpoint`, `list_endpoints`, `delete_endpoint`, `deliveries` |
| `client.workspaces` | `schema`, `validate`, `preview`, `list`, `create`, `get`, `revisions`, `save_revision`, `activate`, `describe`, `catalog`, `draft`, `apply_draft_ops`, `replace_draft`, `draft_changes`, `activate_draft`, `discard_draft` |
| `client.templates` | `list`, `publish` |
| `client.observations` | `accept`, `receipt` |
| `client.activity` | `entities`, `timeline`, `summary`, `analytics`, `series`, `views`, `health`, `incidents`, `identify`, `delete_entity` |
| `client.organizations` | `list`, `get`, `update`, `delete`, `invite`, `cancel_invitation`, `accept_invitation`, `remove_member`, `transfer_ownership`, `leave` |
| `client.capabilities` | `get`, `operations` |

Every resource has an `Async` sibling on `AsyncAxonPush`, and is importable
from `axonpush.resources`.

`events.search()` returns the server search envelope with `.events`. Workspace entity reads return `.entities` and `.next_cursor`; keep server-side scope and pagination when querying large directories.

## Examples

`examples/` contains runnable recipes: quickstart, tracing, webhooks, async, error handling, plus one example per integration. Each reads `AXONPUSH_API_KEY` / `AXONPUSH_TENANT_ID` from your environment. See [`examples/README.md`](examples/README.md) for the full table.

## Advanced

For internal contracts, the resource ownership matrix, the OpenAPI codegen layer, and exception handling internals, see [`SHARED-CONTRACT.md`](SHARED-CONTRACT.md).

Upgrading from an older 0.0.x release? Breaking changes are listed per version in [CHANGELOG.md](CHANGELOG.md); the move to the current API is under `0.0.18`.

## License

MIT
