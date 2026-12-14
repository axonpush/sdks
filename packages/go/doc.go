// Package axonpush is the Go client for axonpush: tracing, logs, errors and
// business telemetry for AI agents and the applications around them.
//
// Import it as
//
//	import axonpush "github.com/axonpush/sdks/packages/go"
//
// Create one Client per process. Configuration comes from options, then
// AXONPUSH_* environment variables (AXONPUSH_API_KEY, AXONPUSH_BASE_URL,
// AXONPUSH_TENANT_ID or AXONPUSH_ORG_ID, AXONPUSH_APP_ID,
// AXONPUSH_CHANNEL_ID, AXONPUSH_ENVIRONMENT, AXONPUSH_TIMEOUT in seconds,
// AXONPUSH_MAX_RETRIES, AXONPUSH_FAIL_OPEN, AXONPUSH_REDACT_KEYS), then
// defaults. No organization id is required: API keys already name theirs.
//
// Every method takes a context.Context first. API resources hang off the
// client (client.Traces, client.Errors, client.Analytics, client.Datasets,
// client.Workflows, ...); their methods and models are generated from the
// server's OpenAPI contract. Failed calls return an *Error that matches a
// sentinel such as ErrNotFound or ErrRateLimited with errors.Is.
//
// Retry-safe requests (reads, event publishes and observations, which carry
// idempotency keys) are retried on connection failures, 408, 429 and 5xx
// responses with a fixed 250ms, 500ms, 1s, 2s, 4s ladder, honouring
// Retry-After, all within the client timeout. Redirects are never followed,
// so the API key never reaches another host.
//
// Telemetry ingest (Events.Publish, Observe, Identify, the slog handler and
// agent runs) fails open by default: a connection failure returns a nil
// result and a nil error so an axonpush outage cannot take down the
// application. Management calls always return their errors.
//
// Events, logs and agent runs join the active trace: a span set with
// ContextWithSpan or by an agent run, or the active OpenTelemetry span when
// the client is built with the otel module's trace source. Trace ids are
// standard 32-hex W3C ids.
package axonpush
