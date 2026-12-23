# Changelog

All notable changes to the axonpush Go SDK are documented here. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning is
[SemVer](https://semver.org/spec/v2.0.0.html).

Releases are tagged `packages/go/vX.Y.Z` for the core module and
`packages/go/otel/vX.Y.Z` for the OpenTelemetry module, as the Go toolchain
requires for modules in a subdirectory.

## [Unreleased]

- The log handler sends records through `POST /events/batch`, up to 50 per
  request, instead of one request per record. A partial batch goes out after
  `LogHandlerOptions.FlushInterval` (200ms). Events the server marks retryable
  are sent again, and one bad record no longer costs the others in its batch.
- `LogHandler.Failed` counts records axonpush refused or could not be reached
  for. They used to disappear when the client failed open. `Dropped` also counts
  records abandoned by `Close`. Both are reported to the client's logger at most
  every 10 seconds, and lost agent events are logged too.
- `LogHandler.Close` and `Flush` are bounded by `LogHandlerOptions.ShutdownTimeout`
  (5s) when their context has no deadline. `Close` cancels a request that is
  still in flight at the deadline.
- `Error.Error()` ends with the failing fields, such as
  `validation failed: body.name: expected length >= 1`.
- **Breaking:** remove the SAR action signing helpers (`SignActionEnvelope` and related),
  `EvidenceRecorder` and task linkage, and the generated services of features the
  server is dropping: `AgentKeys`, `AnnotationQueues`, `Archive`, `AuditProduct`,
  `Branding`, `Comments`, `Datasets`, `Evaluators`, `Experiments`, `Export`,
  `LLMCredentials`, `Monitors`, `Playground`, `Prompts`, `Replays`, `Reports`,
  `SavedQueries`, `ScoreConfigs` and `Topics`. `Audit` keeps `List` and `Verify`.
  `DatasetExports` and `DatasetExportDestinations` stay.

## [0.0.1] - 2026-12-14

First release, at feature parity with the Python, TypeScript and .NET SDKs.

- `axonpush.New` with functional options and the shared `AXONPUSH_*`
  configuration (`AXONPUSH_TIMEOUT` in seconds, `AXONPUSH_ORG_ID` as an alias
  of `AXONPUSH_TENANT_ID`). No organization id is required.
- Services and models generated from `contract/openapi.sdk.json` for every
  operation the other SDKs wrap, plus the server surfaces they reach only
  through their generated clients (datasets, dataset exports, annotation
  queues, evaluators, experiments, prompts, scores, monitors, insights and
  more). `go generate` regenerates them; CI fails when they are stale.
- `Client.Dashboards` lists, reads, validates, creates, updates and deletes
  saved dashboards.
- Optional string fields of PATCH request bodies are `*string`, so an update
  sends only the fields you set and can clear one by setting it to `""`.
- `Events.Publish` with W3C trace ids that join the active span, agent name,
  prompt ids, parent events, dedup keys and environment override. Without a
  channel the server uses the organization's default channel.
- Retries with the shared 250ms to 4s ladder for reads and idempotent ingest,
  honouring `Retry-After`, inside one timeout budget. Redirects are never
  followed, so credentials stay on the configured host.
- Typed `*Error` with `errors.Is` sentinels (`ErrNotFound`, `ErrRateLimited`,
  `ErrConnection`, ...), problem-details parsing and request ids.
- Fail-open telemetry ingest: publishing, observations, identify, logs and
  agent runs swallow connection failures by default. Management calls never do.
- `Client.Agents.Run` records agent runs, model calls, tool calls and
  sub-agent handoffs as GenAI events.
- `NewLogHandler`, a `log/slog` handler that publishes `app.log` events linked
  to the active trace.
- `Observe`, `Identify`, `Group`, `WithRequestContext` and `EvidenceRecorder`.
- Credential masking that matches the server, webhook signature helpers, and
  `iter.Seq2` pagination helpers.
- `github.com/axonpush/sdks/packages/go/otel`: OTLP/HTTP trace export to
  `/v1/traces` with gzip and axonpush headers, GenAI span helpers and a trace
  source that joins events and logs to the active OpenTelemetry span.
