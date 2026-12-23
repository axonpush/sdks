# Changelog

## [0.0.23] - Unreleased

### Upgrade notes

- **Breaking:** with `fail_open=True` (the default), `events.publish`, `observations.accept`, `observe`, `observe_many`, `identify` and `group` no longer raise for any failed request. They log it on the `axonpush.publisher` logger and return `None`. A 401, 422, 429 or 503 used to raise into your app. Set `fail_open=False` to keep the exceptions.
- **Breaking:** every other call, including reads and `workflows.facts`, raises on a connection failure even with `fail_open=True`. It used to return `None`, which looked like an empty result.
- **Breaking:** removed the evidence and compliance helpers: `EvidenceRecorder` and `axonpush.evidence`, `axonpush.sar`, `client.audit_product`, `task_goal=` on the LangChain and Deep Agents handlers, and `.task()` / `listen_for_tasks` on the OpenAI Agents and CrewAI integrations. `client.audit` keeps `list` and `verify` for the log of admin actions. `cryptography` is no longer a dependency.
- `configure_telemetry(environment=...)` now sends the environment to the server. An API key bound to another environment is refused.

### Added

- The background queue sends up to 50 events, or whatever arrived within 200 ms, through `POST /events/batch`. Only the items the server marks `retryable` are sent again. One malformed event no longer affects the others. Servers without the route get single events.
- `http_client=` on `AxonPush` and `AsyncAxonPush` takes your own httpx client. The SDK does not close it.
- `publisher.failed` counts events the server refused or that ran out of retries. `publisher.dropped` counts every event that was not delivered, and `flush()` returns whether the queue was emptied in time.
- `TelemetryHandle.dropped` counts the spans that never reached the server: refused, out of retries, pushed out of a full queue, or left at shutdown.
- `configure_telemetry` takes `timeout`, `max_queue_size`, `max_export_batch_size` and `schedule_delay_millis`.
- `ObserveParams`, `FactsInputBody`, `DeploymentPreviewInputBody`, `RegisterSourceInputBody`, `SourceInputBody` and `ActivateWorkflowInputBody` can be imported from `axonpush`. The old `axonpush._internal` paths still work.

### Changed

- Lost telemetry is logged in one line per cause and interval, with the number of items and the time range they cover, such as `512 spans lost between 2026-12-04T12:00:03Z and 2026-12-04T12:01:02Z`. Losses after the first in an interval used to be left out of the log. OpenTelemetry's own error line for each failed batch is no longer logged for our exporter; its reason is part of our line.
- When the span queue of `configure_telemetry` is full, new spans are dropped and the ones already queued are kept. OpenTelemetry's default is to drop the oldest. It lets `TelemetryHandle.dropped` count every dropped span exactly once.
- `import axonpush` loads resources and generated models on first use. In our measurements it takes about 0.15 s instead of 3 s and adds under 2 MB of memory instead of 40 MB.
- `content_capture_mode` and `max_content_length`, removed in 0.0.22, are accepted again on the clients. They have no effect and raise a `DeprecationWarning`.

### Fixed

- `configure_telemetry` dropped spans at once when a proxy answered 500, 501, or 520 to 530, as Cloudflare does while a server is unreachable. Every 5xx is now retried with backoff within `timeout`.
- One span that could not be converted made `AxonPushSpanExporter` drop the rest of its batch.
- Content that cannot be encoded, and events that contradict the bound request context, no longer raise from `record_genai_content` or a background integration. They are logged.
- Process exit waited for the whole queue when the server was slow or down, about one request timeout per event. Exit now takes at most `shutdown_timeout` (2 seconds), shared by all publishers, and the events left are counted and logged.
- Events lost in an outage were neither counted nor logged, because the publisher took a swallowed connection error for success.
- `AxonPushSpanExporter`, the log handlers and `print()` capture lost every record when given `AsyncAxonPush` on a thread without an event loop. They now send from their own thread.
- `AsyncBackgroundPublisher` keeps queued events when the event loop changes, and reports events left at exit.
- A LangChain, LangGraph or Deep Agents handler shared between requests put every run in one trace. Each root run now has its own.
- Closing a client sends what its background publishers still have queued, within their shutdown budget, and then closes them. Queued events used to fail because the connection was already closed. Events submitted after that are counted and logged.
- Events and agent runs inside `with_context` share one trace even when the thread published or logged something before. Two such blocks on one thread no longer share a trace.
- Any 2xx answer is parsed as success. A status the contract did not list, such as 200 instead of 202, used to return `None`.
- A second `configure_telemetry` call returned a handle whose `flush()` sent nothing. `flush(timeout_ms)` ignored its timeout and reported success for spans the server refused.
- `configure_telemetry` sends `pt_` tokens as `X-Public-Token`, and the environment also applies to a provider that already exists.
- Jobs published through RQ raise on failure, so RQ retries them.

## [0.0.22] - 2026-12-14

- Add `client.dashboards` (sync and async): `list`, `get`, `validate`, `create`, `update` and `delete` for saved dashboards. Writes need an API key with the `dashboards:manage` scope.
- `errors.list`, `errors.get`, `errors.events` and `traces.get` take `app_id` to read one app's data.
- No deprecation warnings on import with the newest dependencies: retries use tenacity 9.2's `multiplier` where available, and the OpenTelemetry log integration no longer imports `opentelemetry._logs` on opentelemetry-api 1.46 and later.
- `AxonPushRunHooks` (OpenAI Agents) sends the model's name when an agent's model is an object such as `OpenAIChatCompletionsModel` or `LitellmModel`. The object itself could not be serialized, so the agent-start event was lost.
- Records dropped because a publisher closed before sending them are reported as such, not as `queue full`, and the warning says to call `flush()` before exit.
- The LangChain, LangGraph, Deep Agents, CrewAI, OpenAI Agents and Anthropic integrations send the agent as `agent_name`, so their events appear under that agent instead of with no agent.
- `events.publish` takes `agent_name`, sent as `gen_ai.agent.name`, so published events are grouped under that agent. `agent_id` stays the agent's id.
- `AxonPushLoggingHandler` built without `client=` and the RQ publisher no longer require `AXONPUSH_TENANT_ID`; the API key already names its organization.
- Events published inside an active OpenTelemetry span now nest under it (`parent_span_id` is the span's id) as well as joining its trace, matching the .NET and TypeScript SDKs.
- Errors carry the API's own explanation. The API answers with RFC 9457 problem details, which were not read, so every error said only `HTTP 422` or `HTTP 401`. The message is now the `detail` (or `title`), followed by each failing field, such as `validation failed: body.name: expected length >= 1`, and `AxonPushError.errors` lists the field problems.
- New trace ids are W3C 32-hex instead of UUID4 and reuse the active OpenTelemetry span's trace id, so published events join the spans of the same run. Log records from the logging and structlog handlers carry the active span's ids.
- **Breaking:** telemetry is always sent in full. Removed `content_capture_mode`, `max_content_length`, the `redacted` preview mode and the `AXONPUSH_CONTENT_CAPTURE` / `AXONPUSH_MAX_CONTENT_LENGTH` environment variables, along with `content_capture` on `configure_telemetry` and `content_capture_default` on integration manifests. Nothing is dropped, previewed or truncated on the client.
- Credential masking now matches the server: secret-named keys (including dotted forms such as `http.request.header.authorization`), Bearer tokens, JWTs, `ak_` keys, PEM private keys and the values of secret query parameters (other parameters stay visible) become `[REDACTED]`. `redact_keys` / `AXONPUSH_REDACT_KEYS` still masks further keys.
- **Breaking:** `record_genai_content` takes `input_messages`, `output_messages`, `system_instructions`, `tool_definitions`, `tool_call_arguments` and `tool_call_result` and sets the matching `gen_ai.*` span attributes instead of emitting `gen_ai.content.prompt` / `gen_ai.content.completion` events.
- `record_genai_response` uses the server's usage names: `gen_ai.usage.reasoning.output_tokens`, `gen_ai.usage.cache_read.input_tokens` and `gen_ai.usage.cache_creation.input_tokens`.
- The Anthropic, LangChain, Deep Agents, CrewAI and OpenAI Agents integrations send full input and output messages, system instructions, tool definitions, tool call arguments and results under the OpenTelemetry GenAI names, plus `gen_ai.usage.*` token counts. LangChain and Deep Agents handle `on_chat_model_start`. The Anthropic tracer reports the response and its usage in one `agent.response` event, replacing `agent.usage`. Removed `result_preview`, `output_preview`, `text_length`, `output_length` and `result_length`.
- Exception diagnostics are sent in full: removed the 32 KB stack trace cap, the 4096-character message cap, the 256-character type cap and the 64-frame traceback limit, along with `MAX_EXCEPTION_STACK_CHARS`, `MAX_EXCEPTION_MESSAGE_CHARS`, `bounded_stack` and `bound_exception_attributes`. Memory stays bounded by the publisher queue.

## [0.0.21] - 2026-11-26

- Add sync/async request-scoped customer attribution with `with_context`, explicit observation bindings, captured background-job context and OpenTelemetry attributes.
- Add scoped workflow fact publishing to generated Python hooks. Bundle CLI/generator 0.1.1 while retaining verifier/bundle format 0.1.0.
- Fix strict typing for request scopes and use a typed OpenTelemetry processor for customer attribution.

## [0.0.20]

- Add workflow deployment preview, apply and status operations. Add customer-side workflow action workers.
- Update billing clients for Polar checkout and capped telemetry overages.

- Add `observe`, `observe_many`, `identify` and `group` on `AxonPush` and `AsyncAxonPush` for the per-installation workspace model: the core observation envelope (`event`, `refs`, `attributes`), batching by 100, profile traits with merge and `None` deletes. Regenerate drafts, catalog, describe, identify and views operations from the contract.
- Add contract-generated business workspace, template, observation and activity resources; immutable revisions, rebuild activation and rollback, pinned template provenance, receipt/projection separation and lifecycle queries.
- Preserve original event occurrence time and stable retry identity.
- Remove gateway routing helpers and runtime moderation/governance/spend enforcement resources from the public SDK surface. Passive tracing, errors, usage and observational alerts remain.
- Fix nested LangChain and Deep Agents runs and OpenTelemetry child spans being dropped: parent linkage is now sent as `parent_span_id`.
- `events.publish` accepts `environment=`, sent as the `X-Axonpush-Environment` header. Fixes the logging handler and OpenTelemetry exporter failing on every publish when `environment` was set.
- `events.search` accepts `service_name`, `operation_name` and `error_type`.
- **Breaking:** `install_sentry` takes `public_token` (a `pt_` public ingest token, or `AXONPUSH_PUBLIC_TOKEN`) instead of `api_key`; the server refuses API keys for Sentry ingest. The DSN project segment is now an integer derived from the channel id, as Sentry SDKs reject non-integer project ids. `channel_id` is optional.


All notable changes to the axonpush Python SDK are documented here. The
format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning is [SemVer](https://semver.org/spec/v2.0.0.html).

## [0.0.19]

### Added
- **New resource surfaces.** `client.dashboards` (list/get/create/update/delete),
  `client.errors` (list/get/events/triage), `client.govern_policies` and
  `client.spend_policies` (list/create/update/delete) are now first-class
  resources, with sync and async siblings.
- **More analytics and governance reads.** `analytics` gained `overview`,
  `heatmap`, `diff`, `ingestion_status`, `dimensions`, `dimension_values`, and
  `latency` (the last three reaching parity with the TypeScript SDK); `alerts`
  gained `occurrences`; `moderation` gained `efficacy`; `organizations` gained
  `leave` and `accept_invitation`.
- **Agent and tool observability surface.** `client.analytics.breakdown()` now
  accepts `dimension="agent"` and `dimension="tool"` (in addition to `model`
  and `provider`); breakdown rows carry the new `error_count` and
  `avg_duration_ms` fields.
- **New event search filters.** `client.events.search()` gained `agent_id`,
  `agent_name`, `tool_name`, and `semantic_kind` filters, so tool-call and
  agent-handoff spans can be sliced directly.
- Tool calls and agent handoffs now surface as spans in traces and event
  search (event types `agent.tool_call.start` / `agent.tool_call.end` /
  `agent.handoff`, carrying `gen_ai.tool.name` and `gen_ai.tool.call.id`
  attributes). The `traces` and `events` DTOs expose these fields (`agent_id`,
  `agent_name`, `tool_name`, `semantic_kind`) via codegen.

### Changed
- Regenerated the `_internal.api` client from the updated backend contract.
- Multi-value trace filters (`service`, `model`, `provider`, ...) now serialize
  as repeated query params (explode), matching the server, so passing more than
  one value per filter applies all of them.

## [0.0.18]

### Changed
- **BREAKING:** Realigned every route and DTO to the Go/Huma backend contract
  (`openapi.sdk.json`). The generated `_internal.api` client now comes from the
  dotted-operationId contract (`createEvent`, `eventsSearch`, `traces.list`,
  `traces.get`, `environments.list`, `apps.*`, `channels.*`, `alerts.*`,
  `analytics.*`, `webhooks.*`, `moderation.*`, `capabilities.get`,
  `user.me.organizations`). Public models are now the DTO facade: `App`
  (`AppDTO`), `Channel` (`ChannelDTO`), `Environment` (`EnvironmentDTO`),
  `Organization` (`OrganizationDTO`), `Event` (`EventOutputBody`), `EventBody`,
  `EventDetails` (`EventDTO`), `TraceSummary`, `UserOrg`, `WebhookEndpoint`
  (`EndpointDTO`), `WebhookDelivery` (`DeliveryDTO`).
- **BREAKING:** `client.events` now exposes `publish()` (`POST /event`, body
  `EventBody` with `channel_id`) and `search()` (`GET /events`). `events.list()`
  was removed (no per-channel list op); use `search(channel_id=...)`.
- **BREAKING:** `client.channels` is app-scoped: `list(app_id)`,
  `get(app_id, channel_id)`, `create(app_id, name)`,
  `update(app_id, channel_id, name=...)`, `delete(app_id, channel_id)`.
- **BREAKING:** `client.environments` is addressed by slug for
  `update`/`delete`/`promote`; `list()` unwraps the envelope and returns a list.
- **BREAKING:** `client.organizations.list()` returns the caller's
  memberships from `GET /users/me/organizations` (unwrapped). `get()` fetches
  the active org (no id arg); `create()` was removed (no contract op).
- **BREAKING:** Renamed the traces resource `traces_v2` → `traces` with
  `list()` (`GET /traces`) and `get(trace_id)` (`GET /traces/{traceId}`).
  `client.traces_v2` remains as a back-compat alias. Removed the trace v2
  `stats` / `facets` / `attribute-keys` / `spans` / `events` operations.
- **BREAKING:** `client.analytics` keeps `breakdown()` and `timeseries()`;
  the removed `compare` op is gone.

### Added
- `client.moderation` (rules CRUD + violations) and `client.capabilities`
  (server flags, scopes, license) resources.
- `EventType` is now defined locally in `axonpush.models` (the contract no
  longer ships the enum); the bundled framework integrations keep using it.

### Removed
- **BREAKING:** Removed the `api_keys` resource and all API-key models. API
  keys are managed by the auth service, not this contract.
- **BREAKING:** Dropped the removed models/aliases `CreateEventDto`,
  `EventType` (as a generated symbol), `EventListResponseDto`, `ApiKey`,
  `ApiKeyCreateResponseDto`, `DeliveryStatus`,
  `WebhookEndpointCreateResponseDto` from the public surface.

### Notes
- The `sync` flag on published events is accepted but ignored by the backend
  (ingest is always asynchronous).
- The transport authenticates `ak_` keys via the `x-axonpush-api-key` header
  (the shared `headers.json` contract fixture still records the legacy
  `X-API-Key` name).

## [0.0.17]

### Removed
- **BREAKING:** Removed the realtime feature. The backend no longer exposes
  MQTT, SSE, WebSocket, or `/auth/iot-credentials`, so the SDK drops the
  `axonpush.realtime` package (`RealtimeClient`, `AsyncRealtimeClient`, topic
  builders, IoT credential helpers), `client.connect_realtime()`, and the
  `paho-mqtt` / `aiomqtt` dependencies. Ingestion is via the resource clients,
  OTLP, and the Sentry DSN compat path. Auth is `ak_` API keys (`X-API-Key`)
  and `pt_` public ingest tokens (`X-Public-Token`).
- **BREAKING:** Removed the evaluation and release-gate surface: the
  `axonpush-eval` console script, the `axonpush.eval` package, and the client
  resources `datasets`, `evaluators`, `experiments`, `evaluation_targets`,
  `gates`, `online_evaluations`, `issues`, `trace_intelligence`, `prompts`, and
  `assessments`. The LLM gateway helpers (`axonpush.gateway`) are unaffected.

## [0.0.16]

### Added
- **OTel-native telemetry (`axonpush.telemetry`).** `configure_telemetry()`
  reuses the application's own OpenTelemetry `TracerProvider` (or creates one),
  attaches a batch OTLP/HTTP exporter to `${base}/v1/traces` with the
  `X-API-Key` and `X-Axonpush-Channel` headers, and returns a handle exposing
  `tracer()`, `flush()`, and `shutdown()`. `genai_span()`,
  `record_genai_response()`, and `record_genai_content()` emit spans under the
  OpenTelemetry GenAI semantic conventions (`gen_ai.*`), with prompt and
  completion carried as span events gated by the content-capture policy
  (`metadata_only` / `redacted` / `full`, credential-shaped keys always
  stripped). This is now the recommended way to send traces. The `otel` extra
  additionally pulls `opentelemetry-exporter-otlp-proto-http`; install with
  `pip install axonpush[otel]`.
- Config resolves from arguments, then `AXONPUSH_BASE_URL` /
  `AXONPUSH_API_KEY` / `AXONPUSH_CHANNEL_ID`. Spans carry a Resource with
  `service.name`, `deployment.environment.name`, and `service.version`. On
  serverless hosts, where the batch processor's `atexit` flush is unreliable,
  `configure_telemetry()` logs a note and the handle exposes `flush()` for
  per-invocation flushing.

### Changed
- The legacy per-framework event-model exporter
  (`axonpush.integrations.otel.AxonPushSpanExporter`, which maps calls to
  `/event` payloads) is now a compatibility path, superseded by OTel-native
  telemetry. It still works and is not removed. Traces from both paths land in
  the same dashboard (`/v2/traces`), reconciled server-side through the OTLP
  normalizer, so call sites can migrate incrementally.

## [0.0.15] – 2026-09-02

Python gets the release gate, and gets it on the same terms as TypeScript. The
`axonpush-eval` binary is new here, and where the two CLIs differed they now
agree: `tools/cli-diff.ts` compares their flags, their exit codes and the keys
of the JSON report on every CI run, because a pipeline is written against those
and not against the language that produced them.

### Added
- **`axonpush-eval`**, the release-gate CLI: replay a dataset revision against
  a local evaluator command, submit each result as it lands, apply the gate.
  Exit codes match TypeScript exactly - `0` passed, `1` blocked, `2` usage,
  `3` API, `4` evaluation, `130` cancelled - so one CI configuration runs
  against either. `fail_open` is off: a gate that passes because the API was
  unreachable is worse than no gate.
- **`client.gates`** - gate policies and the history of gate decisions, sync
  and async.
- `--startup-timeout` and `--configuration`, which only TypeScript had.
- Every resource is exported from `axonpush.resources`. The twelve v2 resources
  reached the client as accessors but never landed there, so
  `from axonpush.resources import Experiments` failed while the eight original
  ones worked.

### Fixed
- **Thresholds never reached the gate.** The CLI sent `minimum-score` and
  friends; the endpoint accepts `minScore` and validates with
  `forbidNonWhitelisted`, so every gated run came back 400.
- **An evaluator that answered with anything but an object crashed the run.**
  The contract declared `output` as an object where the protocol says "any JSON
  value", and the generated model tried to parse `"ADA"` as a dictionary. The
  same applied to dataset item inputs.
- **The runner left experiments running.** It never started the experiment,
  never waited for it to be running, and on interrupt exited without cancelling
  it. It now follows the same lifecycle as TypeScript and submits results per
  item rather than in one batch at the end.
- `--revision` and evaluator versions are strings, as they are in TypeScript.
  Python rejected any revision that was not an integer.
- The JSON report carries `startedAt`, `completedAt` and `lineage`; the JUnit
  file carries `classname`, `time` and a timestamp; the GitHub summary names
  the commit and lists the failed examples. All three were TypeScript-only.
- `mypy --strict` passes, which the publish workflow runs and CI did not.

### Changed
- **Resource accessors are typed and cached.** Each was annotated `Any` and
  rebuilt the resource on every attribute read, so `client.datasets.typo()`
  type-checked cleanly. A descriptor now states the type once.
- **The gate call identifies itself**, sending `source` and the commit and
  branch it gated, so a pipeline reusing an experiment no longer files its
  decision against the commit the experiment was created on.

## [0.0.14] – 2026-05-21

Refreshes the autogenerated API client against the latest backend OpenAPI
spec and fixes the clean-install path. No public-API breakage for SDK
consumers; the changes show up only via the generated client under
``axonpush._internal.api``.

### Fixed

- **Clean `pip install axonpush` was broken**: every model file generated by
  ``openapi-python-client`` top-level-imports ``attrs`` and ``dateutil``,
  but neither was declared in ``[project].dependencies`` - they had been
  pulled in transitively by ``--extra all`` in the dev venv, hiding the
  bug from CI. Added both as runtime deps and added a `minimal-install`
  CI job that runs ``pip install .`` in a clean venv and imports the
  package, so this regresses loudly next time.

### Changed

- **Regenerated API client** to match the current backend schema:
  - ``WebhookEndpointResponseDto.is_active`` → ``active`` (the runtime
    serializer was already sending ``active``; the spec is now truthful).
  - ``ApiKeyCreateResponseDto`` no longer inherits from ``ApiKeyResponseDto``;
    it declares only the fields the create endpoint actually returns
    (``id``, ``key``, ``name``, ``prefix``, ``scopes``, ``environment_id``,
    ``allow_environment_override``, ``created_at``).
  - ``AppResponseDto.channels`` is now optional and 1-D.
  - ``BillingUsageResponseDto`` adds ``trial_ends_at`` and the
    ``trialing`` / ``trial_expired`` subscription-status variants.
  - ``EventIngestResponseDto`` gains an ``id`` alias field (populated by
    the backend's global IdAliasInterceptor) alongside ``event_id``.
  - ``TraceListItemDto`` removed (the backend route no longer exposes it).

## [0.0.13] – 2026-05-05

Quality-of-life fix for traces emitted from LangGraph and modern Chat*
LLM wrappers. The SDK was discarding the most useful identity information
LangChain provides on its callbacks, leaving every event labeled
``chain_type: "unknown"`` / ``model: "ChatOpenAI"`` in the dashboard.

### Fixed

- **`chain_type: "unknown"` for every LangGraph step**: LangGraph compiles
  graph nodes down to anonymous Runnables, which means
  ``on_chain_start(serialized, ...)`` receives ``serialized={}`` and pushes
  the node identity into ``kwargs["name"]`` plus
  ``kwargs["metadata"]["langgraph_node"]``. The handler previously read only
  ``serialized["name"]`` and fell back to the literal string ``"unknown"``,
  so traces were impossible to read for any graph-style agent. The handler
  now derives a name from ``kwargs["name"]`` → ``metadata["langgraph_node"]``
  → ``serialized["name"]`` → last segment of ``serialized["id"]`` → the
  truthful fallback ``"Runnable"``.
- **`model: "ChatOpenAI"` instead of the actual model id**: every LLM
  callback was emitting the LangChain wrapper class name (``ChatOpenAI``,
  ``ChatAnthropic``, …) instead of the configured model. The handler now
  prefers ``kwargs["invocation_params"]["model"|"model_name"]`` (set by
  every modern Chat* integration at call-time) and falls back through
  ``serialized["kwargs"]["model"|"model_name"]`` before landing on the
  class-name fallback.

### Added

- **Per-event metadata enrichment**: every ``on_chain_start`` and
  ``on_llm_start`` now propagates ``langgraph_node``, ``langgraph_step``,
  ``langgraph_triggers``, ``thread_id``, ``run_type``, and ``tags`` from
  LangChain's callback ``**kwargs`` into the event ``metadata`` block, so
  the axonpush UI can group/filter by graph node and tag without needing
  the user to wire a custom ``metadata=`` argument at handler construction.
- New helpers ``derive_runnable_name``, ``derive_model_name``, and
  ``extract_run_metadata`` in ``axonpush.integrations._utils`` (internal -
  used by both the LangChain and DeepAgent handlers).

### Migration

No code changes required. Existing handlers continue to construct the same
way; events that used to land with ``chain_type: "unknown"`` will now show
the real Runnable / LangGraph node name. Dashboards filtering on
``chain_type == "unknown"`` should be retired or updated.

## [0.0.12] – 2026-05-04

Three real-world reliability fixes surfaced by integrating the SDK into
a multi-service production codebase. All three were previously worked
around in user code; this release makes the workarounds unnecessary.

### Fixed

- **Self-instrumentation amplification**: when a project enabled OTel
  HTTPX auto-instrumentation alongside the SDK's `AxonPushSpanExporter`,
  every SDK publish HTTPX call generated an OTel span which the exporter
  re-published, generating another span, and so on. Each SDK request now
  runs inside an OpenTelemetry context that flags both
  `suppress_instrumentation` and `suppress_http_instrumentation`, so any
  HTTP-style OTel instrumentor (httpx, urllib3, aiohttp, …) skips spans
  for our publishes. The `OTEL_PYTHON_HTTPX_EXCLUDED_URLS` workaround is
  no longer needed. Soft-imports `opentelemetry`; no-op when unavailable.
- **`AsyncAxonPush` loop-stall across `asyncio.run()` boundaries**:
  `httpx.AsyncClient` pins its connection pool and a few asyncio
  primitives to the loop where its first request runs. In serverless and
  worker patterns that drive each task with a fresh `asyncio.run(...)`,
  the loop the previous client bound to has already been closed by the
  time the next `asyncio.run` starts; the cached client stalled on
  closed-loop primitives. `AsyncAxonPush` now defers httpx construction
  to first use and rebuilds when the running loop is a different object.
  Comparison uses `is` (not `id()`) because Python may reuse a closed
  loop's id for a freshly-created loop.
- **Silent config-error failures in the background publisher**: every
  failure was logged at WARNING with just the exception text, so an
  invalid `AXONPUSH_ENVIRONMENT` slug or a wrong tenant id silently
  dropped every event. The publisher now distinguishes config errors
  (ValidationError, any 4xx except 429) from transient errors and logs
  config errors at ERROR with the server's hint surfaced and a
  `"this is a configuration error"` callout. Rate-limited per
  `(code, status)` to one log per 60s.

## [0.0.11] – 2026-05-02

`RealtimeClient` and `AsyncRealtimeClient` now connect through the
backend's IoT custom JWT authorizer. Pre-0.0.11 the client expected
a SigV4-signed presigned URL and the default ``mqtt`` WS subprotocol;
the backend has moved to an unsigned custom-authorizer flow that
needs the JWT in the MQTT CONNECT username and ``mqttv5.0`` as the
WS subprotocol - without the SDK update every connect attempt is
rejected with ``AUTHORIZATION_FAILURE``.

### Added
- ``IotCredentials.authorizer_name`` and ``IotCredentials.auth_token``
  decoded from ``/auth/iot-credentials``.

### Fixed
- Sync (paho-mqtt) and async (aiomqtt) clients now pass
  ``username = credentials.auth_token`` and set
  ``Sec-WebSocket-Protocol: mqttv5.0`` on the upgrade request. MQTT
  protocol version bumped to v5 to match.

## [0.0.10] – 2026-05-02

This is the actual `0.0.10` PyPI release. The two stale entries below
(`[0.0.10] – 2026-04-25` and `[0.0.11] – 2026-05-01`) were local bumps that
never shipped to PyPI; their content was a work-in-progress of what
eventually became this entry. Both are kept here as historical trail
markers - everything described in them is included in this release plus
the breaking changes called out below.

### Breaking

- **All IDs are `str` UUIDs on the public boundary.** Previously the SDK
  accepted a mix of `int` and `Union[int, str]` for `app_id`, `channel_id`,
  `event_id`, `trace_id`, `endpoint_id`, `agent_id`, `span_id`,
  `parent_event_id`, `org_id`, `user_id`, `api_key_id`, and
  `release_id`. They are all `str` now. Integration callbacks
  (`channel_id` argument on `AxonPushCallbackHandler`,
  `AxonPushLoggingHandler`, etc.) keep an `int | str` softening alias for
  one release; passing an `int` emits a `DeprecationWarning` and is
  coerced to `str`.
- **Removed `connect_websocket` and the `WebSocketClient` alias.** Use
  `client.connect_realtime()` and `RealtimeClient` (already the
  underlying implementation since v0.1.0).
- **Models moved to a flat `axonpush.models` namespace.** Every public
  model is re-exported from `axonpush.models` over the auto-generated
  `axonpush._internal.api.models` layer:

  ```python
  from axonpush.models import (
      App, Channel, Event, EventDetails, EventType, Environment,
      WebhookEndpoint, WebhookDelivery, Organization, User, ApiKey,
      TraceListItem, TraceSummary, TraceStats,
  )
  # or, equivalently, from axonpush import App, Channel, …
  ```

  Submodule paths like `axonpush.models.events.Event` and
  `axonpush.models.webhooks.WebhookEndpoint` are gone.

### Added

- **OpenAPI-driven HTTP client.** The transport layer at
  `src/axonpush/_internal/api/` is now generated from the backend's
  `/swagger/json` via `openapi-python-client`. Run `make codegen` to
  refresh after a schema change. Every resource method delegates to a
  generated `*_op.sync` / `*_op.asyncio` function - there are no
  hand-rolled HTTP wrappers left.
- **Structured backend errors.** Every `AxonPushError` carries
  `status_code`, `code`, `hint`, and `request_id` parsed from the
  backend's `{ code, message, hint, requestId }` global filter envelope.
  `request_id` falls back to the `X-Request-Id` response header when
  the body doesn't include it.
- **`RetryableError` mixin.** `APIConnectionError`, `RateLimitError`,
  and `ServerError` all subclass it. Catch `RetryableError` to handle
  every transient failure in one branch.
- **`Settings` reads env vars.** `AxonPush()` with zero kwargs now
  works - `Settings` (a `pydantic_settings.BaseSettings` subclass)
  picks up `AXONPUSH_API_KEY`, `AXONPUSH_TENANT_ID`, `AXONPUSH_BASE_URL`,
  `AXONPUSH_ENVIRONMENT`, `AXONPUSH_TIMEOUT`, `AXONPUSH_MAX_RETRIES`,
  and `AXONPUSH_FAIL_OPEN`. Constructor kwargs win over env vars.

### Improved

- **`BackgroundPublisher`** is now properly split into a sync
  (`BackgroundPublisher`) and an async
  (`AsyncBackgroundPublisher`) class. Both have a bounded queue, a
  graceful flush, per-event error isolation, and a re-entrancy guard
  against being called from inside their own worker (the sync/async
  conflation in v0.0.9 was a real bug - async callers were sometimes
  blocking the event loop on the sync queue).
- **Trace propagation in integrations.** `parent_run_id` →
  `parent_event_id` is now correctly threaded through the LangChain,
  Deep Agents, and OpenTelemetry callbacks, so nested chains and
  sub-agents land as a connected tree rather than as siblings.
- **Anthropic integration** captures `prompt_tokens` /
  `completion_tokens` / `total_tokens` from `Message.usage` and
  surfaces them on the published event.

### Fixed

- **`print_capture` no longer leaks file descriptors on uncaught exit.**
  The `atexit` hook now runs even when `setup_print_capture()` was never
  paired with an explicit `unpatch()`.
- **Realtime credential refresh race.** The refresh timer is now
  scheduled only after the broker's CONNACK confirms the initial
  connection landed. If the first connect fails the SDK no longer enters
  a silent reconnect loop - the `ConnectionError` propagates to the
  caller, who can decide how to retry.

### Migration from v0.0.9

1. **Replace `int` IDs with `str` everywhere.** Most callers were
   already using string UUIDs; if you were assembling URLs by hand or
   threading `int` IDs through your storage layer, switch to `str`.
2. **Replace deep model imports with the flat namespace:**

   ```python
   # before
   from axonpush.models.events import Event, EventType
   from axonpush.models.webhooks import WebhookEndpoint

   # after
   from axonpush import Event, EventType, WebhookEndpoint
   ```

3. **Replace `client.connect_websocket()` with `client.connect_realtime()`.**
   The signature is identical; the alias was only there to ease the
   v0.0.9 → v0.1.0 transition.
4. **Audit your error-handling clauses.** If you were catching
   `httpx.HTTPError` directly (because the SDK didn't wrap them), wrap
   with `AxonPushError` instead - every transport failure now flows
   through the SDK's hierarchy.

## [0.0.11] – 2026-05-01 (NEVER SHIPPED)

> Stale local version bump that never reached PyPI. Its content is
> rolled into the actual `0.0.10` release above.

**Breaking**: this release pairs with the backend move from per-app
environments to org-level environments, and reshapes the realtime MQTT
topic to include an env slot.

### Breaking changes
- **MQTT topic shape** now has an environment slot between org and app:

      old:  axonpush/{org}/{app}/{channel}/{eventType}/{agentId}
      new:  axonpush/{org}/{envSlug}/{app}/{channel}/{eventType}/{agentId}

  On subscribe, the env slot wildcards to ``+`` when the caller doesn't
  pass ``environment=...``. On publish, it falls back to the literal
  ``"default"`` so AWS IoT routes the message to the org's default
  environment. All segments are sanitised (``[^a-zA-Z0-9_-] -> _``) to
  match the backend topic-builder - e.g. ``agent.error`` is encoded as
  ``agent_error`` on the wire.
- **Environments are org-level**. The
  ``axonpush.resources.environments`` module now targets
  ``/environments`` (was ``/apps/{appId}/environments``). The ``app_id``
  argument is gone from every method on ``EnvironmentsResource`` /
  ``AsyncEnvironmentsResource``.
- ``Environment`` model drops the per-app ``app_id`` field; gains
  ``environment_id``, ``org_id``, ``slug``, ``is_default``,
  ``is_production``, ``is_ephemeral``, ``expires_at``.

### Added
- ``EnvironmentsResource`` / ``AsyncEnvironmentsResource`` with
  ``list()``, ``create(name, slug=, color=, is_production=,
  is_default=, clone_from_env_id=)``, ``update(env_id, ...)``,
  ``delete(env_id)``, ``promote_to_default(env_id)``. Wired in as
  ``client.environments``.
- ``environment=`` kwarg on
  ``RealtimeClient`` / ``AsyncRealtimeClient`` constructor,
  ``subscribe()``, ``unsubscribe()``, ``publish()``, plus
  ``client.connect_realtime(environment=...)``. Falls through to the
  client-level ``environment`` set on construction (or detected from
  ``AXONPUSH_ENVIRONMENT`` / ``SENTRY_ENVIRONMENT`` / ``APP_ENV`` /
  ``ENV``).
- ``Environment``, ``CreateEnvironmentParams``,
  ``UpdateEnvironmentParams`` exported from
  ``axonpush.models.environments`` (and ``axonpush.Environment``).

### Changed
- Topic-builder helpers ``build_subscribe_topic`` /
  ``build_publish_topic`` accept ``environment=`` (kw-only); subscribe
  wildcards missing slots, publish substitutes ``default`` for env and
  ``_`` for missing agent.

## [0.1.0] – 2026-04-29

**Breaking**: this release pairs with the axonpush AWS-serverless rewrite
of the backend. Realtime moves from Socket.IO to AWS IoT Core MQTT-over-WSS;
SSE is removed; event search drops Lucene strings in favor of typed query
parameters.

### Removed
- `python-socketio[asyncio_client]` extra (was the `websocket` extra). The
  Socket.IO transport is gone; realtime now connects via MQTT-over-WSS to
  AWS IoT Core.
- `httpx-sse` core dependency. Server-Sent Events are no longer used.
- `q` (Lucene) parameter on `events.list()` / `events.search()`. Lucene is
  removed end-to-end.

### Added
- `paho-mqtt` and `aiomqtt` as core dependencies (sync and async MQTT
  transports respectively).
- `axonpush.realtime.RealtimeClient` and `AsyncRealtimeClient` with the
  same public surface as the previous WebSocket clients
  (`connect`, `on_event`, `subscribe(channel, event_type?, agent_id?)`,
  `publish`, `wait`, `disconnect`). The legacy
  `WebSocketClient`/`AsyncWebSocketClient` names are kept as aliases.
- `axonpush.realtime.topics.build_subscribe_topic` /
  `build_publish_topic` - public topic-builder helpers.
- `iot_endpoint` constructor parameter on `AxonPush(...)` and
  `AsyncAxonPush(...)` for callers who want to pre-pin the IoT Core ATS
  endpoint instead of letting `/auth/iot-credentials` return it.
- Typed event-query kwargs on `events.list()` / `events.search()`:
  `channel_id`, `app_id`, `environment_id`, `event_type` (str or list),
  `agent_id`, `trace_id`, `since`, `until`, `cursor`, `limit`,
  `payload_filter` (dict, JSON-encoded over the wire).
- `axonpush.resources.events_query.EventQuery` - Pydantic model mirroring
  the backend Zod schema.

### Changed
- `client.connect_websocket()` is now an alias for the new
  `client.connect_realtime()` (returns a `RealtimeClient`/`AsyncRealtimeClient`
  backed by MQTT). Existing callers keep working unchanged.
- `channels.subscribe_sse()` / `subscribe_event_sse()` retained as
  deprecation shims that internally open an MQTT subscription. They emit
  a `DeprecationWarning` on first call and will be removed in v0.2.0.

## [0.0.10] – 2026-04-25 (NEVER SHIPPED)

> Stale local version bump that never reached PyPI. Its content is
> rolled into the actual `0.0.10` release at the top of this file.

This release pairs with a server-side change: axonpush now keys
retry-idempotency on a server-generated `dedup_key` UUID per record
instead of the user-facing `identifier`. Distinct logical events that
share an `identifier` (e.g. many log records on the same logger name)
all persist as separate rows. Requires axonpush server with the
`AddEventDedupKeyAndSwapIndex` migration applied; older servers will
silently dedupe by `identifier`, same as before.

### Fixed
- Reconciled the version-string mismatch: `_version.py` (was `0.0.8`)
  now matches `pyproject.toml` and dist METADATA at `0.0.10`.

### Changed
- **`BackgroundPublisher`** now layers on top of stdlib
  `logging.handlers.QueueListener` instead of a hand-rolled worker
  thread. Public surface (`submit` / `flush` / `close`) and behavior
  unchanged; ~140 LOC removed.
- **Severity mapping** in `axonpush.integrations._otel_payload` now
  delegates to the canonical `opentelemetry._logs.severity.std_to_otel`
  when `opentelemetry-api` is installed (which it is whenever the
  `[otel]` extra is). Falls back to a small inline table otherwise.

### Notes for callers
- No SDK API changes. Every call site that constructs
  `BackgroundPublisher`, calls `events.publish`, or uses any of the
  observability integrations keeps working untouched.
- If you were working around the silent dedup-by-`identifier` bug with
  per-record unique suffixes (e.g. `f"{record.name}.{ts}.{seq}"`), you
  can drop that workaround once your axonpush server is on the
  matching release. The plain `record.name` flows through and each
  record persists.

## [0.0.9] – earlier

Previous PyPI release. No CHANGELOG entry.
