# Changelog

## [Unreleased]

- The `ILogger` provider sends records through `POST /events/batch`, up to 50 per request, instead of one request per record. A partial batch goes out after `AxonPushLoggerOptions.FlushInterval` (200 ms). Records the server marks retryable are sent again, and one bad record no longer costs the others in its batch.
- `AxonPushLoggerProvider.DroppedCount` and `FailedCount` count lost records. A full queue, an outage and a disposal that ran out of time used to lose them silently.
- Disposing the provider cancels a request still in flight at `ShutdownTimeout`. It used to keep running after disposal.
- `AxonPushSpanExporter` sends one export as batches of up to 50 spans instead of one blocking request per span, counts lost spans in `FailedCount`, and stops a running export when the exporter shuts down.
- **Breaking:** remove `AxonPush.Evidence` (`EvidenceRecorder`) and `client.AuditProduct`. `client.Audit` keeps `ListAsync` and `VerifyAsync`. The server is dropping these features.

## [0.0.9] - 2026-12-14

- Add `client.Dashboards` (`ListAsync`, `GetAsync`, `ValidateAsync`, `CreateAsync`, `UpdateAsync`, `DeleteAsync`) for saved dashboards. Writes need an API key with the `dashboards:manage` scope.
- `Errors.ListAsync`, `Errors.GetAsync`, `Errors.EventsAsync` and `Traces.GetAsync` take an `appId` filter.
- `PublishRequest.AgentName` sends `gen_ai.agent.name`, so published events are grouped under that agent, as in Python and TypeScript.
- `AxonPushException` carries the API's explanation: `Detail` and `Errors` (new `AxonPushFieldError`) are read from the problem-details body, and the message ends with them, such as `validation failed: body.name: expected length >= 1`. Before, only the status line and the raw `ResponseBody` were kept.
- Add `client.Agents`: `RunAsync` records an agent run (`agent.start` / `agent.end`), `ModelCall` a `chat` span with tokens and cost, `ToolAsync` an `execute_tool` span with arguments, result and duration, and `SubAgentAsync` an `agent.handoff` plus a child run. Runs and tool calls are the current `Activity` while they execute, exceptions are reported once and rethrown, and publishing happens in the background. New `samples/AgentRun`.
- Add an `ILogger` provider: `ILoggingBuilder.AddAxonPush(...)` publishes log records as `app.log` events with severity, message, template, structured state, scopes and exception attributes, joined to the active Activity's trace and span. Records are queued and sent in the background.
- `AxonPushSpanExporterOptions.ChannelId` is optional. The legacy span exporter falls back to the client's `ChannelId`, then to the organization's default channel, instead of throwing.
- Add `client.Traces` (`ListAsync`, `GetAsync`, `GroupsAsync`, `GroupMembersAsync`) and `client.Errors` (`ListAsync`, `GetAsync`, `EventsAsync`, `TriageAsync`), generated from the server contract. Multi-value query filters are sent as repeated parameters and booleans as `true`/`false`.
- Published events always carry W3C trace and span ids. Without an explicit `TraceId` they join the active `Activity` (OpenTelemetry span): logs (`app.log`, `agent.log`) take its span id and other events become its children. With no Activity a fresh 32-hex trace id is minted. Events used to go out with no trace id at all, so they never appeared in trace views or next to the spans of the same run. Request contexts also ignore non-W3C (hierarchical) Activities instead of recording an all-zero trace id.
- `PublishRequest.ChannelId` is optional. It falls back to `AxonPushOptions.ChannelId` (`AXONPUSH_CHANNEL_ID`), which was read but never used, then to the organization's default channel.
- `AxonPushOptions.TenantId` is optional. API keys already name their organization, and a tenant id that did not match it made every control-plane call (workspaces, identify, observations, telemetry reads) fail with 409.
- Telemetry is sent in full. Remove `ContentCaptureMode`, `AxonPushTelemetryOptions.ContentCapture`, `AxonPushTelemetryOptions.MaxContentLength`, `AxonPushSpanExporterOptions.ContentCapture`, `TelemetryHandle.ContentCapture` and `TelemetryHandle.MaxContentLength`. Nothing is dropped, previewed (`[REDACTED_PREVIEW]`) or truncated (`[TRUNCATED]`) any more.
- Credential masking now matches the server: secret-named keys (including dotted forms such as `http.request.header.authorization`), Bearer tokens, JWTs, `ak_` keys, PEM private keys and the values of secret-looking URL query parameters become `[REDACTED]`. Other query parameters stay visible. `RedactKeys` still adds extra key names.
- `GenAi.RecordContent` now sets the semantic-convention attributes `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions`, `gen_ai.tool.definitions`, `gen_ai.tool.call.arguments` and `gen_ai.tool.call.result` instead of `gen_ai.content.prompt` / `gen_ai.content.completion` span events. Its `prompt`, `completion`, `contentCapture` and `maxContentLength` parameters are removed.
- `GenAi.RecordResponse` records reasoning and cache usage as `gen_ai.usage.reasoning.output_tokens`, `gen_ai.usage.cache_read.input_tokens` and `gen_ai.usage.cache_creation.input_tokens`.
- Semantic Kernel: `AddAxonPushTelemetry` and `AddAxonPushTelemetryForSemanticKernel` always enable prompt and completion diagnostics. The `enableSensitiveData` parameter is removed.

## [0.0.8] - 2026-11-26

- Add request-scoped customer attribution with `BeginContext`, explicit observation bindings, captured background-job context and OpenTelemetry attributes.
- Regenerate workflow and diagnostic operations for customer filtering and the deployed backend contract. Release AxonPush, AxonPush.Otel and AxonPush.SemanticKernel together.

## [0.0.7]

- Add workflow deployment preview, apply and status operations.
- Update billing clients for Polar checkout and capped telemetry overages.

- Add contract-generated business workspace, template, observation and activity resources; immutable revisions, rebuild activation and rollback, pinned template provenance, receipt/projection separation and lifecycle queries.
- Preserve original event occurrence time and stable retry identity.
- Remove gateway routing helpers and runtime moderation/governance/spend enforcement resources from the public SDK surface. Passive tracing, errors, usage and observational alerts remain.


All notable changes to the axonpush .NET SDKs are documented here. The
format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning is [SemVer](https://semver.org/spec/v2.0.0.html).

## [0.0.5]

### Fixed
- **API-key header renamed to `x-axonpush-api-key`.** `ak_` API keys are now
  sent on the `x-axonpush-api-key` header the backend expects; previously they
  were sent on `X-API-Key`, which the current backend ignores. `pt_` public
  ingest tokens continue to use `X-Public-Token`.

## [0.0.6]

### Added
- **`user.feedback` event type.** `EventType.UserFeedback` maps to the backend's
  Sentry-compatible user-feedback ingest, so feedback events carry a stable
  well-known type.
- **Agent and tool observability event types.** `EventType` now exposes the
  full agent-lifecycle vocabulary (`AgentStart`, `AgentEnd`, `AgentError`,
  `AgentMessage`, `AgentHandoff`, `AgentLlmToken`) alongside the existing
  tool-call constants (`AgentToolCallStart`, `AgentToolCallEnd`). Tool calls
  and agent handoffs surface as spans server-side, carrying `gen_ai.tool.name`
  and `gen_ai.tool.call.id` attributes emitted by the OTel exporter.
- **`pt_` public ingest tokens.** When `ApiKey` starts with `pt_`, the client
  sends it on `X-Public-Token` instead of `X-API-Key`, so untrusted or
  browser-side callers can publish without a full API key.
- **OTel-native telemetry (`AxonPush.Otel.Telemetry`).**
  `AxonPushTelemetry.ConfigureTelemetry(...)` builds a self-owned
  `TracerProvider` that exports GenAI spans as real OTLP over HTTP to
  `{BaseUrl}/v1/traces` with the `X-API-Key` and `X-Axonpush-Channel` headers,
  returning a `TelemetryHandle` with `Flush(timeoutMs)` and `Dispose()`. Apps
  that already own a provider reuse it with
  `TracerProviderBuilder.AddAxonPushTelemetry(...)`, which attaches the exporter
  and resource without taking ownership. `GenAi.StartSpan` / `RecordResponse` /
  `RecordContent` emit spans under the OpenTelemetry GenAI semantic conventions
  (`gen_ai.*`), with prompt and completion carried as span events gated by
  `ContentCaptureMode` (`MetadataOnly` / `Redacted` / `Full`, secret-shaped keys
  always stripped). This is now the recommended way to send traces. Depends on
  `OpenTelemetry.Exporter.OpenTelemetryProtocol`.
- Config resolves from the options callback, then `AXONPUSH_BASE_URL` /
  `AXONPUSH_API_KEY` / `AXONPUSH_CHANNEL_ID` (or `IConfiguration`). Spans carry a
  Resource with `service.name`, `deployment.environment.name`, and
  `service.version`. On serverless hosts, where the batch processor's exit flush
  is unreliable, call `TelemetryHandle.Flush(...)` at the end of each
  invocation.

### Changed
- The legacy per-framework event-model exporter (`AxonPushSpanExporter` /
  `AddAxonPushExporter`, which maps `Activity` events to `/event` payloads) is
  now a compatibility path, superseded by OTel-native telemetry. It still works
  and is not removed. Traces from both paths land in the same dashboard
  (`/v2/traces`), reconciled server-side through the OTLP normalizer, so call
  sites can migrate incrementally.

## Unreleased audit platform

- Add generated archive and audit-workflow resource methods from the shared
  server contract, preserving authorization and response envelopes.
- Publish versioned evidence schemas and trusted-key offline verification docs.
- Preserve declared task identity across background publisher handoffs without
  leaking task context between unrelated work.
