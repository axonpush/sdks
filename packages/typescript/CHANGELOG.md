# Changelog

## [Unreleased]

- Background publishing (pino, winston, console capture, the span exporter and `BackgroundPublisher`) sends events through `POST /events/batch`, up to 50 per request, instead of one request per event. A partial batch goes out after `flushIntervalMs` (default 200). Events the server marks retryable are sent again, and one bad event no longer costs the others in its batch. Events carry the time they were submitted.
- Losses are counted. `BackgroundPublisher.failedCount` counts events axonpush refused or could not be reached for, which used to disappear while `failOpen` was on. `droppedCount` also counts events submitted after close. Both are available from `stats()` on the pino stream, console capture handle and span exporter, and `axonPushStats()` on the winston transport. The SDK logger reports them at most every 10 seconds.
- `flush()` waits at most 5 seconds by default instead of forever, and resolves `false` when events are still pending. `close()` counts what it abandons.
- `BullMQPublisher` is bounded: `queueSize` (default 1000) limits enqueues waiting for Redis, `close()` waits at most `shutdownTimeoutMs`, and `failedCount` counts enqueues Redis refused. The worker no longer fails open, so BullMQ retries a job during an outage instead of marking it done. Jobs carry their dedup key, trace and span ids and the time they were submitted, so a retry is the same event and not a second one in another trace. A `signal` is no longer copied into the job, where it broke the request.
- A call that fails open logs a warning, at most every 10 seconds.
- The LangChain and LangGraph handlers start one trace per root run. A handler kept for the life of a process used to put every run in one trace. Pass `traceId` for the old behavior.
- **Breaking:** remove action signing (`actionSigning`, the `AXONPUSH_SIGNING_KEY`, `AXONPUSH_AGENT_ID`, `AXONPUSH_AGENT_RUN_ID` and `AXONPUSH_SIGNING_LIFETIME` variables and the SAR helpers), `EvidenceRecorder`, `taskGoal` and the integrations' `task()` helpers, and `client.auditProduct`. `client.audit` keeps `list` and `verify`. The server is dropping these features.

## [0.0.15] - 2026-12-14

- Add `client.dashboards`: `list`, `get`, `validate`, `create`, `update` and `delete` for saved dashboards. Writes need an API key with the `dashboards:manage` scope.
- `errors.list`, `errors.get`, `errors.events` and `traces.get` accept `appId` to read one app's data.
- OpenAI Agents tool-call and hand-off events, and every Google ADK event, carry `gen_ai.agent.name`, so they appear under their agent instead of with no agent. Checked live against `@openai/agents` 0.23 and `@google/adk` 2.6.
- The LangChain, LangGraph, LlamaIndex, Mastra, Vercel AI and Anthropic integrations send their `agentId` as the agent name too, for the same reason.
- `AxonPushLangGraphHandler` no longer splits one graph run across two traces when no `traceId` is given: its node events now share the LangChain events' trace.
- Works with OpenTelemetry JS 2.x. The peer ranges only allowed 1.x, so `npm install` failed with a peer conflict next to OpenTelemetry 2, and `configureTelemetry` called `new Resource()` and `provider.addSpanProcessor()`, both removed in 2.x. Peers now accept `^1.18.0 || ^2.0.0`; the resource is built with `resourceFromAttributes` when available, and the span processor is attached to a 2.x provider's processor list. A provider the SDK creates itself is registered with `register()`, so active-span context works across `await`.
- New trace ids reuse the active OpenTelemetry span's trace id, as in Python and .NET. Events published inside a span join its trace and nest under it (`parentSpanId`). Before, every publish started its own trace, so events never appeared next to the spans of the same run.
- The winston and pino transports pick trace ids per record: the configured `traceId`, else the active OpenTelemetry span (the log takes its span id), else the bound trace, else a fresh trace. They used to stamp one trace, chosen when the transport was created, on every record.
- `events.publish` takes `agentName`, sent as `gen_ai.agent.name`, as in Python. It was ignored before.
- Errors carry the API's own explanation. The API answers with RFC 9457 problem details, which were not read, so messages fell back to the HTTP status text. The message is now the `detail` (or `title`), followed by each failing field, such as `validation failed: body.name: expected length >= 1`, and `AxonPushError.errors` (new `FieldError` type) lists the field problems.
- **Breaking:** telemetry is sent in full, as given. Removed `contentCaptureMode`, `maxContentLength`, the `AXONPUSH_CONTENT_CAPTURE` and `AXONPUSH_MAX_CONTENT_LENGTH` environment variables, the `redacted` preview mode (`[REDACTED_PREVIEW]`) and `[TRUNCATED]` cutting. `configureTelemetry` no longer takes `contentCapture`.
- Credential masking now matches the server: secret-named keys (including dotted forms such as `http.request.header.authorization`), Bearer tokens, JWTs, `ak_` keys and private keys are masked, and only the values of secret-looking URL query parameters are replaced, keeping other parameters. `redactKeys` / `AXONPUSH_REDACT_KEYS` still mask extra keys. New exports in `redaction.ts`: `maskCredentials`, `maskText`, `isSecretKey`; `redactTelemetry` in that module is removed (`client.redactTelemetry` remains).
- **Breaking:** `recordGenaiContent` takes `inputMessages`, `outputMessages`, `systemInstructions`, `toolDefinitions`, `toolCallArguments`, `toolCallResult`, `handle` and `redactKeys`, and sets the matching `gen_ai.*` span attributes instead of `gen_ai.content.*` span events.
- `recordGenaiResponse` uses `gen_ai.usage.reasoning.output_tokens`, `gen_ai.usage.cache_read.input_tokens` and `gen_ai.usage.cache_creation.input_tokens`.
- Integrations (Anthropic, LangChain, LangGraph, LlamaIndex, Mastra, Google ADK, OpenAI Agents, Vercel AI) send full request and response content under the GenAI semconv names: `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions`, `gen_ai.tool.definitions`, `gen_ai.tool.call.arguments`, `gen_ai.tool.call.result`, plus `gen_ai.usage.*` tokens. Previews, lengths and 500/2000 character cuts are gone. The LangChain handler adds `handleChatModelStart`.
- **Breaking:** removed the `truncate` helper export and the console capture `maxBodyLength` option; log bodies are sent in full.
- Exception diagnostics are sent in full: removed the 32 KB stack trace cap, the 4096-character message cap and the 256-character type cap, along with `MAX_EXCEPTION_STACK_LENGTH` and `MAX_EXCEPTION_MESSAGE_LENGTH`. `boundedExceptionContext` is renamed `exceptionContext`; error cause chains are kept to any depth (cycles are marked `[circular cause]`) and native errors now include their `cause`. Memory stays bounded by the publisher queue.

## [0.0.14] - 2026-11-26

- Add request-scoped customer attribution with `withContext`, explicit observation bindings, captured background-job context and OpenTelemetry attributes.
- Add scoped workflow fact publishing to generated YAML, Zod and Effect hooks. Bundle CLI/generator 0.1.1 while retaining verifier/bundle format 0.1.0.

## [0.0.13]

- Add workflow deployment preview, apply and status operations. Add customer-side workflow action workers. Add Zod and Effect Schema providers for the shared workflow verifier.
- Update billing clients for Polar checkout and capped telemetry overages.

- Add `client.observe`, `client.identify` and `client.group` for the per-installation workspace model: the core observation envelope (`event`, `refs`, `attributes`), batching by 100, profile traits with merge and null deletes. Regenerate drafts, catalog, describe, identify and views operations from the contract.
- Add contract-generated business workspace, template, observation and activity resources; immutable revisions, rebuild activation and rollback, pinned template provenance, receipt/projection separation and lifecycle queries.
- Preserve original event occurrence time and stable retry identity.
- Remove gateway routing helpers and runtime moderation/governance/spend enforcement resources from the public SDK surface. Passive tracing, errors, usage and observational alerts remain.
- **Breaking:** `installSentry` takes `publicToken` (a `pt_` public ingest token, or `AXONPUSH_PUBLIC_TOKEN`) instead of `apiKey`, and `buildSentryDsn` takes a public token; the server refuses API keys for Sentry ingest. The DSN project segment is now an integer derived from the channel id (new `sentryProjectId` export), as Sentry SDKs reject non-integer project ids. `channelId` is optional.
- Fix the per-call `environment` on `events.publish` being silently ignored; it is now sent as the `X-Axonpush-Environment` header and overrides the client default.
- `traces.list` passes through every `GET /traces` filter (`q`, `service`, `operation`, `model`, `agent`, `tool`, `errorsOnly`, `minDurationMs`, `sort`, ...); previously all but the window and paging were dropped. `TraceListParams` is now the generated query type.
- `events.search` accepts `serviceName`, `operationName` and `errorType`.
- Add the `@axonpush/sdk/integrations/bullmq` sub-path export.
- Widen the `@opentelemetry/sdk-trace-base`, `sdk-trace-node` and `resources` peer ranges to `^1.18` to match the docs; nothing newer is used. The 2.x SDK is not supported (`configureTelemetry` uses the 1.x `Resource` class and `addSpanProcessor`).


## [0.0.12]

### Added
- **New resource surfaces.** `dashboards` (list/get/create/update/delete),
  `errors` (list/get/events/triage), `governPolicies` and `spendPolicies`
  (list/create/update/delete) are now first-class resources on the client.
- **More analytics and governance reads.** `analytics` gained `overview`,
  `heatmap`, `diff`, and `ingestionStatus`; `alerts` gained `occurrences`;
  `moderation` gained `efficacy`; `organizations` gained `leave` and
  `acceptInvitation`.
- **Agent and tool observability surface.** `analytics.breakdown()` now accepts
  `dimension: "agent"` and `dimension: "tool"` (in addition to `model` and
  `provider`); breakdown rows carry the new `errorCount` and `avgDurationMs`
  fields.
- **New event search filters.** `events.search()` gained `agentId`, `agentName`,
  `toolName`, and `semanticKind` filters, so tool-call and agent-handoff spans
  can be sliced directly.
- Tool calls and agent handoffs now surface as spans in traces and event search
  (event types `agent.tool_call.start` / `agent.tool_call.end` /
  `agent.handoff`, carrying `gen_ai.tool.name` and `gen_ai.tool.call.id`
  attributes). The trace and event DTOs (`EventDto`) expose `agentId`,
  `agentName`, `toolName`, and `semanticKind` via codegen.

### Changed
- Regenerated the `_internal/api` client from the updated backend contract.
- Multi-value trace filters (`service`, `model`, `provider`, ...) now serialize
  as repeated query params (explode), matching the server, so passing more than
  one value per filter applies all of them.

## [0.0.11]

### Changed
- **BREAKING:** Realigned the entire client to the Go/Huma backend contract
  (regenerated from `contract/openapi.sdk.json`). Routes and DTOs now match the
  Go API: `POST /event` (`createEvent`, body `EventBody` with `channel_id`),
  `GET /events` (`eventsSearch`), `GET /traces` + `GET /traces/{traceId}`,
  and DTO models (`AppDto`, `ChannelDto`, `EnvironmentDto`, `EventDto`,
  `OrganizationDto`, `UserOrgDto`) with envelope response bodies.
- **BREAKING:** `client.channels` methods are now app-scoped
  (`/apps/{appId}/channels/...`): `get(appId, channelId)`,
  `update(appId, channelId, fields)`, `delete(appId, channelId)`.
- **BREAKING:** `client.environments` is keyed by `slug` instead of id.
- **BREAKING:** `client.organizations`: dropped `create()` (org creation is
  owned by the auth service); `get()`/`update()` now act on the active org
  (no id argument); `list()` returns membership records
  (`UserOrg[]`, unwrapped from `/users/me/organizations`).
- `list()` accessors (`apps`, `channels`, `environments`, `organizations`,
  `webhooks`, `moderation`) unwrap the envelope and return the inner array.
- Auth header is `x-axonpush-api-key` for `ak_` keys (`pt_` public ingest
  tokens still use `X-Public-Token`).

### Added
- `client.traces` (`list`, `get`) replaces the old trace-v2 surface.
- `client.moderation` (`listRules`, `createRule`, `deleteRule`,
  `listViolations`) and `client.capabilities` (`get`).
- Standalone `EventType` union (canonical members widened to `string`), since
  the backend no longer publishes a closed event-type enum.

### Removed
- **BREAKING:** `client.apiKeys` and `ApiKeysResource` (API keys are managed by
  the auth service).
- **BREAKING:** `client.events.list()` (per-channel listing); use
  `client.events.search({ channelId })`.
- **BREAKING:** trace-v2 `stats`, `facets`, `attributeKeys`, `events`, and
  `spans` search endpoints, and `analytics.compare`. `client.tracesV2` remains
  as a deprecated alias of `client.traces`.

## [0.0.10]

### Removed
- **BREAKING:** Removed the realtime feature. The backend no longer exposes
  MQTT, SSE, WebSocket, or `/auth/iot-credentials`, so the SDK drops
  `client.connectRealtime()`, `RealtimeClient`, the `src/realtime` module
  (topic builders, IoT credential helpers, and their types
  `IotCredentials`, `RealtimeOptions`, `SubscribeFilters`, `TopicParts`,
  `PublishData`), the `iotEndpoint` / `wsUrl` options
  (`AXONPUSH_IOT_ENDPOINT` / `AXONPUSH_WS_URL`), and the `mqtt` dependency.
  Ingest over the REST client, OTLP, or the Sentry DSN compat path. Auth is
  `ak_` API keys (`X-API-Key`) and `pt_` public ingest tokens
  (`X-Public-Token`).
- **BREAKING:** Removed the evaluation and release-gate surface: the
  `axonpush-eval` CLI (`bin`), the `@axonpush/sdk/evaluation` entry point and its
  exports (`runLocalEvaluation`, `HttpEvaluationApi`, `captureGitLineage`,
  `toGitHubSummary`, `toJsonReport`, `toJUnitXml`, `EXIT_CODES`,
  `EvaluationApiError`, and the associated types), and the client resources
  `datasets`, `evaluators`, `experiments`, `evaluationTargets`, `gates`,
  `onlineEvaluations`, `issues`, `traceIntelligence`, `prompts`, and
  `assessments`. The LLM gateway helpers (`openaiGateway`, `anthropicGateway`,
  `gatewayHeaders`) are unaffected.

## [Unreleased]

### Added
- **OTel-native telemetry (`@axonpush/sdk/telemetry`).** `configureTelemetry()`
  reuses an existing OpenTelemetry SDK `TracerProvider` (or creates a
  `NodeTracerProvider`), attaches a batch OTLP/HTTP exporter to
  `${base}/v1/traces` with the `X-API-Key` and `X-Axonpush-Channel` headers, and
  resolves to a `TelemetryHandle` with `flush()`, `shutdown()`, and `tracer()`.
  `genaiSpan()`, `recordGenaiResponse()`, and `recordGenaiContent()` emit spans
  under the OpenTelemetry GenAI semantic conventions (`gen_ai.*`), with prompt
  and completion carried as span events gated by the content-capture policy
  (`metadata_only` / `redacted` / `full`, credential-shaped keys always
  stripped). This is now the recommended way to send traces. The OpenTelemetry
  SDK packages (`@opentelemetry/sdk-trace-node`,
  `@opentelemetry/exporter-trace-otlp-http`, `@opentelemetry/resources`) are
  optional peers loaded lazily; install them alongside the SDK. `flushAfterInvocation`
  wraps a serverless handler to flush buffered spans per invocation.
- Config resolves from options, then `AXONPUSH_BASE_URL` / `AXONPUSH_API_KEY` /
  `AXONPUSH_CHANNEL_ID`. Spans carry a Resource with `service.name`,
  `deployment.environment.name`, and `service.version`.

### Changed
- The legacy per-framework event-model exporter (`AxonPushSpanExporter` from
  `@axonpush/sdk/integrations/otel`, which maps calls to `/event` payloads) is
  now a compatibility path, superseded by OTel-native telemetry. It still works
  and is not removed. Traces from both paths land in the same dashboard
  (`/v2/traces`), reconciled server-side through the OTLP normalizer, so call
  sites can migrate incrementally.

### Fixed
- **Multi-tenant transport now uses per-instance settings.** Each `AxonPush`
  facade owns its own `Transport` bound to that instance's resolved settings, so
  concurrent clients with different API keys or base URLs in the same process no
  longer race over a single mutable module-global settings slot. The global slot
  remains only for low-level diagnostics and tests.

## [0.0.8] – 2026-09-02

The release that makes the release gate installable. Everything below has been
in the repository for months and in none of your builds: `axonpush-eval`, the
evaluation runner it drives and the twelve v2 resources all landed after 0.0.7
was tagged, so the published package had no `bin` entry at all and the GitHub
Action that runs `npx --package @axonpush/sdk axonpush-eval` could not start.

### Added
- **`axonpush-eval`**, the release-gate CLI. It replays an immutable dataset
  revision against a local evaluator command, submits each result as it lands,
  applies the gate and exits `0` passed, `1` blocked, `2` usage, `3` API, `4`
  evaluation, `130` cancelled. It writes a JSON report, a JUnit file and a
  GitHub Actions summary. The evaluator is your own command reading one JSON
  object on stdin and writing one on stdout; nothing of yours is uploaded.
- **`client.gates`** - gate policies and the history of gate decisions:
  `listPolicies`, `getPolicy`, `savePolicy`, `deletePolicy` and `listRuns`.
  Store the thresholds once and every pipeline inherits them.
- **The v2 resource surface**: datasets, experiments, evaluators, evaluation
  targets, prompts, alerts, assessments, analytics, issues, online evaluations,
  trace intelligence and trace search v2.
- **Every resource is exported from the package root.** Only the eight original
  ones were, so `import { ExperimentsResource } from "@axonpush/sdk"` failed.
- Agent telemetry helpers and the contract fixtures replayed as conformance
  tests, so the topic grammar and header names cannot drift per language.

### Fixed
- **Creating an experiment always failed.** `createExperiment` read `id` from a
  response that carries `experimentId`, so `axonpush-eval --target …` - the
  first thing a new user runs - exited 3 every time.
- **Thresholds never reached the gate.** The CLI sent `minimumScore` and
  friends; the endpoint accepts `minScore` and validates with
  `forbidNonWhitelisted`, so every gated run came back 400. Two of the
  conversions are more than a rename: `--max-score-regression` is a positive
  tolerance while the API takes the lowest acceptable delta, and the ratio
  options are fractions while the API takes percentages.
- `--max-failure-rate` is exposed; the API always accepted it.
- The JUnit report now includes the gate itself as a test case when it blocks,
  so CI shows what failed rather than only a non-zero exit code.
- The evaluation calls route through the same transport chokepoint as every
  other request, so retries and error mapping behave the same.
- The build emits the `./integrations/*` and `./evaluation` subpaths the
  package advertises.

### Changed
- **The gate call now identifies itself.** It sends `source`, and the commit and
  branch it gated, so a pipeline that reuses an experiment no longer files its
  decision against the commit the experiment was created on.
- **Breaking - two path parameters swapped order.** They followed the contract's
  parameter order rather than the URL's, so
  `assessments.delete(assessmentId, traceId)` is now
  `assessments.delete(traceId, assessmentId)` and
  `datasets.exportRevision(datasetId, format, revision)` is now
  `datasets.exportRevision(datasetId, revision, format)`. Both take two strings,
  so the old order was silently wrong rather than a type error.

## [0.0.7] – 2026-05-05

Quality-of-life fix for traces emitted from LangGraph and modern
Chat\* LLM wrappers. The SDK was discarding the most useful identity
information LangChain.js provides on its callbacks, leaving every
event labeled `chain_type: "unknown"` / `model: "ChatOpenAI"` in the
dashboard.

### Fixed
- **`chain_type: "unknown"` for every LangGraph step**: LangGraph
  compiles graph nodes down to anonymous Runnables, which means
  `handleChainStart(serialized, ...)` receives `serialized={}` and
  pushes the node identity into the trailing `runName` arg +
  `metadata.langgraph_node`. The handler was reading only
  `serialized.name` and falling back to the literal string
  `"unknown"`, so traces were impossible to read for any graph-style
  agent. The handler now derives a name from `runName` →
  `metadata.langgraph_node` → `serialized.name` → last segment of
  `serialized.id` → the truthful fallback `"Runnable"`.
- **`model: "ChatOpenAI"` instead of the actual model id**: every
  LLM callback was emitting the LangChain wrapper class name
  (`ChatOpenAI`, `ChatAnthropic`, …) instead of the configured
  model. The handler now prefers
  `extraParams.invocation_params.{model,model_name,model_id}` (set
  by every modern Chat\* integration at call-time) and falls back
  through `extraParams.{model,…}` and `serialized.kwargs.{model,…}`
  before landing on the class-name fallback.

### Added
- **Per-event metadata enrichment**: every `handleChainStart` and
  `handleLLMStart` now propagates `langgraph_node`, `langgraph_step`,
  `langgraph_triggers`, `thread_id`, `run_type`, and `tags` from
  LangChain's trailing positional callback args into the event
  `metadata` block, so the axonpush UI can group/filter by graph
  node and tag without needing the user to wire a custom `metadata`
  at handler construction.
- New helpers `deriveRunnableName`, `deriveModelName`, and
  `extractRunMetadata` exported from `axonpush/integrations/_base`
  (used by both `langchain.ts` and `langgraph.ts`).

### Migration
No code changes required. `handleChainStart` and `handleLLMStart`
now accept the trailing positional args LangChain.js already passes
(`tags`, `metadata`, `runType`, `runName` for chain start;
`extraParams`, `tags`, `metadata`, `runName` for LLM start) - old
callers that ignored those args keep working.

## [0.0.6] – 2026-05-02

`RealtimeClient` now connects through the backend's IoT custom JWT
authorizer. Pre-0.0.6 the client expected a SigV4-signed presigned
URL and mqtt.js's default `mqtt` WS subprotocol; the backend has
moved to an unsigned custom-authorizer flow that needs the JWT in
the MQTT CONNECT username and `mqttv5.0` as the WS subprotocol -
without the SDK update every connect attempt is rejected with
`AUTHORIZATION_FAILURE`.

### Added
- `IotCredentials.authorizerName` and `IotCredentials.authToken`
  re-exported from `/auth/iot-credentials`.

### Fixed
- MQTT CONNECT now passes `username = credentials.authToken` (the
  bearer JWT) and `wsOptions.protocol = "mqttv5.0"`. Subscribes
  start succeeding against AWS IoT Core's unsigned custom authorizer.
- `protocolVersion` bumped to `5` to match the WS subprotocol.

## [0.0.5] – 2026-05-02

The 0.0.5 release rebuilds the transport layer on top of an
OpenAPI-generated client and standardises the public surface around
string UUIDs. Every integration was audited for re-entrancy and
shutdown-safety alongside the rewrite.

### Breaking

- **All IDs are `string` UUIDs on the public boundary.** `orgId`,
  `appId`, `channelId`, `environmentId`, `eventId`, `traceId`,
  `endpointId`, `userId`, `apiKeyId`, `releaseId`, `agentId`, `spanId`,
  and `parentEventId` no longer accept `number`. Integrations still
  accept `number` for `channelId` as a v0.0.4 softening - a one-time
  `console.warn` is emitted via `coerceChannelId(...)` and the value is
  stringified.
- **HTTP layer rewritten on top of `@hey-api/openapi-ts`.** The
  generated client lives at `src/_internal/api/` and is regenerated by
  `bun run codegen` against a running backend on `:3000`. SDK code goes
  through `client.invoke(op, args)` - a single chokepoint that owns
  retries, fail-open, and exception mapping. The hand-rolled
  `openapi-fetch` wrappers under `src/transport.ts` and the per-resource
  fetch helpers were removed.
- **`WebSocketClient` and `connectWebSocket()` aliases removed.** Use
  `RealtimeClient` and `connectRealtime()`.
- **`ChannelsResource.subscribe()` SSE shim removed.** Subscribe in
  realtime via `connectRealtime()`.
- **`events.list()` returns `EventListResponseDto`**
  (`{ data, meta }`), not a bare array. Read `.data` for the events.
- **Models moved to flat `axonpush.models` re-exports of generated
  types.** `App`, `Channel`, `Event` (formerly `AxonEvent`),
  `EventDetails`, `EventType`, `Environment`, `WebhookEndpoint`,
  `WebhookDelivery`, `ApiKey`, `Organization`, `User`, `TraceListItem`,
  `TraceSummary` are now type-only re-exports of their `*ResponseDto`
  generated forms. Import them from `@axonpush/sdk`.
- **Constructor argument shape stabilised.** `new AxonPush(options?)`;
  every option falls through to its `AXONPUSH_*` env var when omitted.
  The legacy positional-argument form is gone.

### Added

- **`ChannelsResource.list(appId)`** - returns the channels under an app.
  Backed by a new `GET /channel?appId=` route on the backend.
- **`EventType` widens to accept arbitrary strings while keeping
  autocomplete** for the canonical members. Defined as
  `CanonicalEventType | (string & {})`. The closed enum is exported as
  `CanonicalEventType` for callers who want to enforce it.
- **`WebhookDeliveryStatus`** exported from the public surface so
  callers can pattern-match on `delivery.status` directly.
- **`AxonPush.connectRealtime` is now strongly typed** as
  `(opts?: RealtimeOptions) => Promise<RealtimeClient>` - no more
  `Promise<unknown>` cast at every call site.
- **`Event.id` is populated alongside `Event.eventId`.** The backend's
  `IdAliasInterceptor` aliases the primary key to `id` on every
  response; `EventIngestResponseDto` now declares both, so callers can
  rely on either field without a cast.
- **Settings-style env-var resolution.** `AXONPUSH_API_KEY`,
  `AXONPUSH_TENANT_ID`, `AXONPUSH_ORG_ID`, `AXONPUSH_APP_ID`,
  `AXONPUSH_BASE_URL`, `AXONPUSH_ENVIRONMENT`, `AXONPUSH_IOT_ENDPOINT`,
  `AXONPUSH_WS_URL`, `AXONPUSH_TIMEOUT`, `AXONPUSH_MAX_RETRIES`,
  `AXONPUSH_FAIL_OPEN`. `new AxonPush()` with zero args now works.
- **Backend exception envelope** (`{ code, message, hint, requestId }`)
  is parsed onto every `AxonPushError`. Subclasses preserve
  `statusCode`. `RateLimitError.retryAfter` is parsed from the
  `Retry-After` header.
- **`RetryableError` tagging mixin.** `APIConnectionError`,
  `RateLimitError`, and `ServerError` are recognised as retryable; user
  code can subclass `RetryableError` to opt extra errors in.
- **Built-in retry loop** with exponential backoff
  `[250, 500, 1000, 2000, 4000] ms` honouring `Retry-After`. Configurable
  via `maxRetries`.
- **Examples directory.** Ten runnable examples in `examples/` covering
  quickstart, tracing, realtime, multi-agent fan-out, webhooks, error
  handling, LangChain, winston, Sentry, and OpenTelemetry.

### Improved

- **`BackgroundPublisher`:** bounded queue with explicit overflow policy
  (`drop-oldest` | `drop-newest` | `block`), graceful flush on `close`,
  per-event error isolation, and serverless detection that warns when
  callers should call `flush()` (or wrap with `flushAfterInvocation`).
- **Re-entrancy guards on `pino` / `winston` / `console` integrations**
  via `AsyncLocalStorage`, so SDK-internal logging cannot loop through
  user-installed handlers.
- **`langchain` / `langgraph` / `deepagents` / `otel` propagate
  `parentRunId` → `parentEventId`** instead of flattening every span
  under a single trace root.
- **`anthropic.ts`** records `usage.input_tokens`,
  `usage.output_tokens`, and `stop_reason`, plus a `streamMessage` async
  generator for token-by-token capture.
- **`console.ts`** restores stdio on `process.on('exit' | 'beforeExit'
  | 'uncaughtException')`, so a crash mid-capture doesn't leave the
  process with redirected `console.*`.
- **Realtime credential refresh** uses backoff `[5, 15, 30, 60] s` (was
  a hardcoded 30 s). Refresh is only scheduled after the broker confirms
  the connection.
- **Topic builders** sanitise non-alphanumeric segments (e.g.
  `agent.error` → `agent_error`) so AWS IoT Core accepts them.

### Migration guide (0.0.4 → 0.0.5)

1. **Replace numeric IDs with string UUIDs** in every call to
   `apps.*`, `channels.*`, `webhooks.*`, `events.publish({ channelId })`,
   etc. Compile errors will point at every site.
2. **Replace `connectWebSocket()` with `connectRealtime()`** and rename
   imports of `WebSocketClient` to `RealtimeClient`. The public methods
   (`connect`, `subscribe`, `unsubscribe`, `publish`, `onEvent`,
   `disconnect`, `wait`) are unchanged.
3. **Update `channels.subscribe(...)` callers** to subscribe through
   `realtime.subscribe({ channelId }, callback)` instead.
4. **Adjust `events.list(channelId)` callers** to read `.data` from the
   returned `EventListResponseDto`. Pagination cursors are surfaced on
   `.meta`.
5. **Drop hand-imported model paths.** Replace
   `import { ... } from "@axonpush/sdk/dist/schema"` with
   `import { ... } from "@axonpush/sdk"`.
6. **Optional:** delete any custom retry/backoff wrappers - the SDK now
   handles `RetryableError` natively. Keep your wrapper only if you need
   a non-default policy.

## 0.0.4 and earlier

See `git log` and the previous CHANGELOG entries reproduced below.

### 0.1.0 (pre-0.0.5 internal numbering)

- Realtime transport replaced with MQTT-over-WSS against AWS IoT Core.
  `WebSocketClient` aliased to `RealtimeClient`. Presigned WSS URLs
  fetched from `GET /auth/iot-credentials` with 60 s pre-emptive
  refresh. `socket.io-client` removed; `mqtt` (^5) added.
- SSE removed. `SSESubscription` and `client.channels.subscribe(...)` /
  `subscribeToEvent(...)` kept as deprecation shims.
- `events.search()` / `events.list()` Lucene removed. Both calls now
  accept `EventQueryParams` (`channelId?`, `appId?`, `environmentId?`,
  `eventType?`, `agentId?`, `traceId?`, `since?`, `until?`,
  `payloadFilter?`, `cursor?`, `limit?`).
- `AxonPushConfig` / `AxonPushOptions` gained optional `wsUrl`,
  `iotEndpoint`, `orgId`, `appId`. `wsUrl` / `iotEndpoint` are
  decoupled from `baseUrl`.

### 0.0.11

- **MQTT topic shape changed.** Topics now embed an environment slug
  between the org and app segments
  (`axonpush/{orgId}/{envSlug}/{appId}/{channelId}/{eventType}/{agentId}`).
- **Environments are org-level.** `client.environments` exposes `list`,
  `create`, `update`, `delete`, `promoteToDefault`. The previous
  per-app endpoint `GET /apps/:appId/environments` was removed.
- **Schema regenerated.** Several response types renamed to their
  `*ResponseDto` forms.
- **ID parameters are now strings** on `apps.*`, `channels.*`,
  `apiKeys.revoke`, `webhooks.*`. `events.list(channelId)` /
  `events.publish({ channelId })` accepted `string | number`.

## Unreleased audit platform

- Add generated archive and audit-workflow resource methods from the shared
  server contract, preserving authorization and response envelopes.
- Publish versioned evidence schemas and trusted-key offline verification docs.
- Preserve declared task identity across background publisher handoffs without
  leaking task context between unrelated work.
