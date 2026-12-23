# axonpush Go SDK

Tracing, logs, errors and business telemetry for AI agents and the
applications around them, from Go.

```
go get github.com/axonpush/sdks/packages/go@v0.0.1
go get github.com/axonpush/sdks/packages/go/otel@v0.0.1   # optional OpenTelemetry export
```

Requires Go 1.24 or newer. The core module has no dependencies outside the
standard library. OpenTelemetry support lives in the separate `otel` module.

## Quickstart

```go
package main

import (
	"context"
	"log"

	axonpush "github.com/axonpush/sdks/packages/go"
)

func main() {
	// Reads AXONPUSH_API_KEY, AXONPUSH_BASE_URL and the rest of the
	// AXONPUSH_* variables. Options override them.
	client, err := axonpush.New(axonpush.WithEnvironment("production"))
	if err != nil {
		log.Fatal(err)
	}
	ctx := context.Background()

	_, err = client.Events.Publish(ctx, axonpush.PublishParams{
		Identifier: "order.refunded",
		AgentName:  "support",
		Payload:    map[string]any{"order": "o_42", "amount": 19.99},
	})
	if err != nil {
		log.Print(err)
	}

	traces, err := client.Traces.List(ctx, &axonpush.TracesListParams{Limit: 20})
	if err != nil {
		log.Fatal(err)
	}
	for _, t := range traces.Traces {
		log.Println(t.TraceID)
	}
}
```

No channel or organization id is needed. Without a channel the server uses
the organization's default channel, and API keys already name their
organization.

## Configuration

| Option | Variable | Default |
|---|---|---|
| `WithAPIKey` | `AXONPUSH_API_KEY` | none |
| `WithBaseURL` | `AXONPUSH_BASE_URL` | `https://api.axonpush.xyz` |
| `WithTenantID` / `WithOrgID` | `AXONPUSH_TENANT_ID`, alias `AXONPUSH_ORG_ID` | none |
| `WithAppID` | `AXONPUSH_APP_ID` | none |
| `WithChannelID` | `AXONPUSH_CHANNEL_ID` | the organization's default channel |
| `WithEnvironment` | `AXONPUSH_ENVIRONMENT` | none |
| `WithTimeout` | `AXONPUSH_TIMEOUT` (seconds) | 30s |
| `WithMaxRetries` | `AXONPUSH_MAX_RETRIES` | 3 |
| `WithFailOpen` | `AXONPUSH_FAIL_OPEN` | true |
| `WithRedactKeys` | `AXONPUSH_REDACT_KEYS` (comma separated) | none |

`ak_` API keys are sent as `x-axonpush-api-key` and `pt_` public ingest tokens
as `X-Public-Token`. `WithHTTPClient` swaps the HTTP client, `WithLogger`
receives warnings about swallowed failures, and `axonpush.Default()` returns
an optional process-wide client built from the environment.

## Resources

Every method takes a `context.Context` first. Services hang off the client:
`Traces`, `Errors`, `Events`, `Analytics`, `Telemetry`, `Alerts`, `Apps`,
`Channels`, `Environments`, `Webhooks`, `Organizations`, `Capabilities`,
`Workspaces`, `Templates`, `Observations`, `Activity`, `Workflows`, `Audit`,
`DatasetExports`, `DatasetExportDestinations`, `Scores`, `Insights` and more. Their methods and
request and response types are generated from the server contract, so they
always match the API.

Optional query parameters are plain structs where zero values are omitted;
optional booleans are pointers (`axonpush.Ptr(true)`). Cursor-paginated reads
have iterators:

```go
for span, err := range client.Traces.AllSpans(ctx, traceID, nil) {
	if err != nil {
		return err
	}
	fmt.Println(span.OperationName)
}
```

## Errors

Failed calls return `*axonpush.Error` with the status, backend code, message,
hint, field errors and request id. The error text ends with the failing fields,
such as `validation failed: body.name: expected length >= 1`. Match categories with `errors.Is`:

```go
_, err := client.Apps.Get(ctx, appID)
switch {
case errors.Is(err, axonpush.ErrNotFound):
case errors.Is(err, axonpush.ErrRateLimited):
case axonpush.IsRetryable(err):
}
```

Sentinels: `ErrAuthentication`, `ErrForbidden`, `ErrNotFound`,
`ErrValidation`, `ErrConflict`, `ErrRateLimited`, `ErrServer`,
`ErrConnection`, `ErrRedirect` and `ErrMissingAPIKey`.

Reads, event publishes and observations (which carry idempotency keys) are
retried after connection failures, 408, 429 and 5xx responses, waiting 250ms,
500ms, 1s, 2s, then 4s, or the server's `Retry-After`, all within the
timeout. Other writes are never retried. Redirects are never followed, so the
API key cannot leak to another host.

Telemetry ingest fails open: when axonpush cannot be reached,
`Events.Publish`, `Observe`, `Identify`, the log handler and agent runs return
a nil result and a nil error instead of failing your application.
Authentication and validation errors still surface, and management calls
always return their errors. Turn this off with `WithFailOpen(false)`.

## Traces

Events, logs and agent runs join the active trace. Trace ids are standard
32-hex W3C ids. The active span comes from, in order:

1. a span set with `axonpush.ContextWithSpan` or by an agent run or tool call,
2. the active OpenTelemetry span, when the client is built with
   `axonpush.WithTraceSource(axonpushotel.TraceSource)`,
3. otherwise a new trace is started.

Logs take the active span's id; other events become its children.

## Agent runs

```go
err := client.Agents.Run(ctx, "support", func(ctx context.Context, run *axonpush.AgentRun) error {
	run.ModelCall(ctx, axonpush.ModelCall{
		Model: "gpt-5", Provider: "openai",
		InputTokens: 120, OutputTokens: 18,
		InputMessages: messages, OutputMessages: reply,
	})
	order, err := axonpush.RunTool(ctx, run, "lookup_order", args,
		func(ctx context.Context) (Order, error) { return orders.Get(ctx, id) })
	if err != nil {
		return err
	}
	run.SetOutput(order.Status)
	return run.SubAgent(ctx, "refunds", refundAgent)
}, axonpush.WithInput(question))
```

A run publishes `agent.start` and `agent.end`, model calls become `chat`
spans with token usage and cost, tool calls become `execute_tool` spans with
arguments, result and duration, and sub-agents add an `agent.handoff`. An
error is recorded once as `agent.error` and returned unchanged. Content is
recorded in full; only credentials are masked. Events are sent in the
background and `Run` waits for them before returning.

## Logs with log/slog

```go
handler := axonpush.NewLogHandler(client, &axonpush.LogHandlerOptions{
	Next: slog.NewTextHandler(os.Stderr, nil), // keep console output
})
defer handler.Close(context.Background())
slog.SetDefault(slog.New(handler))

slog.InfoContext(ctx, "refund issued", "order", "o_42")
```

Records become `app.log` events with severity, message, attributes (groups
are dotted), optional source location and exception attributes for `error`
values. They are linked to the span active in the context they are logged with.

Records are queued and sent in the background, up to 50 per request, at most
`FlushInterval` (200ms) after they were logged. `handler.Dropped()` counts
records that were never delivered because the queue was full or the handler
closed first; `handler.Failed()` counts records axonpush refused or could not be
reached for. Losses are also reported to the client's logger, at most every 10
seconds. `Close` waits until its context ends, or `ShutdownTimeout` (5s) when the
context has no deadline, then cancels what is in flight and counts it as dropped.

## OpenTelemetry

```go
import axonpushotel "github.com/axonpush/sdks/packages/go/otel"

client, _ := axonpush.New(axonpush.WithTraceSource(axonpushotel.TraceSource))
tel, err := axonpushotel.Install(ctx, axonpushotel.Config{Client: client, ServiceName: "support-agent"})
defer tel.Shutdown(ctx)

ctx, span := axonpushotel.StartGenAISpan(ctx, tel.Tracer(""), axonpushotel.GenAISpan{
	Operation: "chat", RequestModel: "gpt-5", Provider: "openai",
})
axonpushotel.RecordContent(span, axonpushotel.Content{InputMessages: messages}, client.RedactKeys()...)
axonpushotel.RecordResponse(span, axonpushotel.Response{InputTokens: 12, OutputTokens: 40})
span.End()
```

Spans are exported as OTLP/HTTP protobuf to `{base URL}/v1/traces` with gzip,
`x-axonpush-api-key` and, when configured, `X-Axonpush-Channel`. `Install`
attaches to your tracer provider, or to the global SDK provider, and only
creates and registers one when there is none. Call `tel.Flush(ctx)` at the
end of each invocation on serverless hosts. Pick one plane per model call:
either a GenAI span or `Agents`, not both.

## Business telemetry

```go
ctx, err := axonpush.WithRequestContext(ctx, axonpush.RequestContext{
	WorkspaceID: "ws_1", Environment: "production",
	Subjects: map[string]string{"user": userID},
})
_, err = client.Observe(ctx, "ws_1", axonpush.Observation{
	Event: "ticket.resolved",
	Refs:  map[string]string{"ticket": "t_42"},
})
_, err = client.Identify(ctx, "ws_1", "user", userID, map[string]any{"plan": "pro"})
```

`VerifyWebhookV2` checks
`X-AxonPush-Signature-V2` signatures on webhook deliveries.

## Development

```
cd packages/go
go generate ./...   # regenerate services_gen.go and models_gen.go from contract/
go vet ./... && go test ./...
cd otel && go vet ./... && go test ./...
```

`internal/gen` reads `contract/openapi.sdk.json`; never edit the `_gen.go`
files by hand. `internal/gen/operations.txt` lists each contract operation
and the Go method that calls it.

## Releasing

Go modules in a subdirectory are versioned by path-prefixed tags. Release the
core module first, then the OpenTelemetry module:

```
git tag packages/go/v0.0.1
git tag packages/go/otel/v0.0.1
```

Before tagging, keep `version.go`, the top entry of `CHANGELOG.md` and the
core version required by `otel/go.mod` in step; `tools/check-versions.ts`
checks them. `otel/go.mod` replaces the core module with `../` for local
development; the Go toolchain ignores that for consumers.
