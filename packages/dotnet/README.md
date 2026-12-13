# axonpush for .NET

[axonpush](https://axonpush.xyz) ships three NuGet packages for .NET:

| Package | What it does |
| --- | --- |
| `AxonPush` | HTTP client for the AxonPush events API. |
| `AxonPush.Otel` | OpenTelemetry span exporter that maps `Activity` events to AxonPush. Reusable for any .NET OpenTelemetry workload. |
| `AxonPush.SemanticKernel` | One-call telemetry layer for Microsoft Semantic Kernel. Flips the GenAI diagnostic switch and wires the exporter for you. |

Targets `net8.0` and above.

## Workflow deployments

Install the core client with `dotnet add package AxonPush --version 0.0.9`.
Use a workspace-scoped API key and select the environment explicitly.

```csharp
using AxonPush;

using var client = new AxonPushClient(new AxonPushOptions {
    ApiKey = Environment.GetEnvironmentVariable("AXONPUSH_API_KEY")
});
var deployments = await client.Workflows.DeploymentsAsync("my-workspace", environment: "dev");
```

`client.Workflows` also exposes deployment preview and apply, simulation, facts,
cases and action operations. Simulation calls the hosted verifier. For offline
contract generation and fixture testing, use the TypeScript or Python SDK.

## Business operations

The SDK provides typed workspace authoring, immutable revisions, pinned templates,
metadata-only observation ingestion/receipts and exact activity queries. See the
[shared operations contract](../../AGENT_OPERATIONS.md) for schemas, access,
privacy, lifecycle alerts and pilot verification. Capture content remains opt-in;
source lifecycle adapters must apply their own allowlist before buffering.


## Install

For a Semantic Kernel project:

```bash
dotnet add package AxonPush.SemanticKernel
```

For a generic OpenTelemetry project:

```bash
dotnet add package AxonPush.Otel
```

For raw publish access:

```bash
dotnet add package AxonPush
```

## Quickstart: Semantic Kernel

```csharp
using Microsoft.SemanticKernel;
using AxonPush.SemanticKernel;

var builder = Kernel.CreateBuilder();
builder.AddAzureOpenAIChatCompletion("gpt-4o-mini", endpoint, apiKey);

builder.AddAxonPushTelemetry(
    client => { client.ApiKey = "ak_..."; },
    exporter => { exporter.ChannelId = "..."; exporter.Environment = "production"; });

var kernel = builder.Build();
```

That single `AddAxonPushTelemetry` call:

1. Flips Semantic Kernel's GenAI diagnostic switches so the kernel emits OpenTelemetry spans for chat completions, function calls, and prompt rendering, with prompts and completions included.
2. Subscribes a `TracerProvider` to every `Microsoft.SemanticKernel.*` activity source.
3. Attaches the axonpush span exporter, batched in the background.

## Authentication

`ApiKey` accepts two ingest credentials. The client routes them to the right header by prefix:

| Credential | Header | Prefix | Use |
| --- | --- | --- | --- |
| API key | `X-API-Key` | `ak_` | Server-side ingestion and management. Full resource access, scoped per key. |
| Public ingest token | `X-Public-Token` | `pt_` | Browser and untrusted clients. Publish-only, safe to ship in a frontend. |

## Standalone OpenTelemetry use

```csharp
using OpenTelemetry;
using OpenTelemetry.Trace;
using AxonPush.Otel;

using var tracerProvider = Sdk.CreateTracerProviderBuilder()
    .AddSource("MyApp")
    .AddAxonPushExporter(
        client => { client.ApiKey = "ak_..."; },
        exporter => { exporter.ChannelId = "..."; })
    .Build();
```

The exporter is a plain `BaseExporter<Activity>`. `AddAxonPushExporter` wraps it in a `BatchActivityExportProcessor` with sensible defaults.

## OpenTelemetry-native telemetry

`AxonPush.Otel.Telemetry` ships GenAI spans as real OTLP over HTTP to `{BaseUrl}/v1/traces`, routed by the `X-Axonpush-Channel` header and authed by `X-API-Key`. Spans follow the OpenTelemetry GenAI semantic conventions (`gen_ai.*`), so they are portable to any OTLP backend, not just AxonPush. This is the recommended way to send traces. It uses the standard `OpenTelemetry.Exporter.OpenTelemetryProtocol` exporter, batched and non-blocking.

Config resolves from the options callback, then the matching `AXONPUSH_BASE_URL` / `AXONPUSH_API_KEY` / `AXONPUSH_CHANNEL_ID` environment variable (or `IConfiguration` when you pass one).

When the app already owns a `TracerProvider`, reuse it with `AddAxonPushTelemetry` on the builder so the app keeps its own instrumentation and only gains the AxonPush exporter:

```csharp
using OpenTelemetry;
using OpenTelemetry.Trace;
using AxonPush.Otel.Telemetry;

using var provider = Sdk.CreateTracerProviderBuilder()
    .AddSource("axonpush")
    .AddAxonPushTelemetry(out var handle, o =>
    {
        o.ServiceName = "my-agent";
        o.Environment = "prod";
        o.ServiceVersion = "1.4.0";
    })
    .Build();
```

When the app does not already own a provider, `ConfigureTelemetry` builds a self-owned one and returns a `TelemetryHandle` for flushing and disposal:

```csharp
using var handle = AxonPushTelemetry.ConfigureTelemetry(o =>
{
    o.ServiceName = "my-agent";
    o.Environment = "prod";
});
```

Wrap a model call in a GenAI span with the `GenAi` helpers. `StartSpan` opens a CLIENT activity on your `ActivitySource` (default source name `"axonpush"`):

```csharp
using System.Diagnostics;
using AxonPush.Otel.Telemetry;

var source = new ActivitySource("axonpush");

using (var span = GenAi.StartSpan(source, operation: "chat", requestModel: "gpt-4o", system: "openai"))
{
    // ... call the model ...
    GenAi.RecordResponse(span,
        responseModel: "gpt-4o",
        inputTokens: 12,
        outputTokens: 48,
        cacheWriteTokens: 0);
    GenAi.RecordContent(span,
        inputMessages: """[{"role":"user","parts":[{"type":"text","content":"What is the weather in Leeds?"}]}]""",
        outputMessages: """[{"role":"assistant","parts":[{"type":"text","content":"Sunny."}],"finish_reason":"stop"}]""",
        systemInstructions: """[{"type":"text","content":"You are a weather assistant."}]""",
        handle: handle);
}
```

`RecordContent` sets the GenAI semantic-convention attributes `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions`, `gen_ai.tool.definitions`, `gen_ai.tool.call.arguments` and `gen_ai.tool.call.result`. Strings are recorded as given and structured values are JSON-serialised. `RecordResponse` records usage as `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.usage.reasoning.output_tokens`, `gen_ai.usage.cache_read.input_tokens` and `gen_ai.usage.cache_creation.input_tokens`.

On serverless hosts (AWS Lambda and friends) the batch processor's exit flush is unreliable because the container is frozen between invocations. Call `handle.Flush(timeoutMs)` at the end of each invocation; `handle.Dispose()` flushes and tears down the provider when the handle owns it (it is a no-op when the app owns the provider via `AddAxonPushTelemetry`).

### Which should I use

The OTel-native path above is the recommended way to send traces. The legacy per-framework event-model exporter (`AxonPushSpanExporter` / `AddAxonPushExporter`, which maps `Activity` events to `/event` payloads) still works and is kept for compatibility, but it is being superseded by OTel-native. Frame it as the compatibility path: keep it if you already depend on channel fan-out on the events plane, otherwise reach for `AxonPush.Otel.Telemetry`. Traces from both land in the same trace views (`GET /traces`); the server reconciles them through the OTLP normalizer, so you can migrate call sites incrementally without a gap in your traces.

## Agent runs

`client.Agents` records an agent run with GenAI semantic-convention names, without setting up OpenTelemetry. A run sends `agent.start` and `agent.end`; model calls become `chat` spans with token usage and cost; tool calls become `execute_tool` spans with arguments, result and duration; `SubAgentAsync` records an `agent.handoff` and runs the sub-agent as a child. An exception thrown in a run or tool marks it failed, is reported once as `agent.error`, and is rethrown.

```csharp
using AxonPush.Agents;

var answer = await client.Agents.RunAsync("planner", async run =>
{
    run.ModelCall("gpt-4o-mini", provider: "openai", inputTokens: 120, outputTokens: 45, costUsd: 0.0123,
        inputMessages: messages, outputMessages: reply, duration: elapsed);

    var flights = await run.ToolAsync("search_flights", new { from = "CCU", to = "LBA" },
        () => flightApi.SearchAsync("CCU", "LBA"));

    await run.SubAgentAsync("booker", booker => BookAsync(booker, flights));
    return "Booked";
}, input: "Plan a trip to Leeds");
```

Each run and tool call is the current `Activity` while it executes, so `ILogger` records and other events inside it attach to its span, and a run started inside an OpenTelemetry span joins that trace. Events are sent in the background and awaited when the outermost run finishes; publishing failures never fail the agent. When `costUsd` is omitted the server estimates it from the model price list. See [`samples/AgentRun`](samples/AgentRun).

## Logging (`ILogger`)

`AddAxonPush()` on `ILoggingBuilder` sends `Microsoft.Extensions.Logging` records as `app.log` events. Each record carries its level (as OTel severity), formatted message, message template, structured state, scope values and exception (`exception.type`, `exception.message`, `exception.stacktrace`). Records logged inside an `Activity` or OpenTelemetry span take its trace and span ids, so they appear on that span in the trace view. Records are buffered and sent in the background; logging never waits on the network.

```csharp
using AxonPush.Logging;

builder.Logging.AddAxonPush(o => o.MinimumLevel = LogLevel.Information);

logger.LogError(ex, "Charge {ChargeId} failed", chargeId);
```

`AddAxonPush()` uses the `AxonPushClient` registered in DI, or builds one from the `AXONPUSH_*` environment variables. Pass a client explicitly with `AddAxonPush(client, ...)`. Options: `ChannelId`, `AgentId`, `MinimumLevel`, `EventType` (`app.log` or `agent.log`), `QueueCapacity`, `ShutdownTimeout`, `IncludeScopes`. Call `AxonPushLoggerProvider.FlushAsync` before a serverless invocation ends.

## Reading traces and errors

`client.Traces` and `client.Errors` read what was ingested, with the same filters as the API and the Python SDK. List filters such as `agent` or `model` take several values.

```csharp
var traces = await client.Traces.ListAsync(agent: new[] { "planner" }, errorsOnly: true, limit: 20);
var trace = await client.Traces.GetAsync(traces!.Traces![0].TraceId);
var issues = await client.Errors.ListAsync(status: "unresolved", q: "timeout");
var samples = await client.Errors.EventsAsync(issues!.Issues![0].Fingerprint);
```

`Traces.GroupsAsync` / `GroupMembersAsync` group traces by operation, agent, client or user. `Errors.TriageAsync` resolves, ignores or assigns an issue.

## Environment variables

`AxonPushOptions.FromEnvironment` (called internally) reads:

| Variable | Default | Notes |
| --- | --- | --- |
| `AXONPUSH_API_KEY` | required | API key. |
| `AXONPUSH_TENANT_ID` | (none) | Optional organization id sent as `x-tenant-id`. API keys already name their organization; a mismatched value makes control-plane calls fail with 409. |
| `AXONPUSH_BASE_URL` | `https://api.axonpush.xyz` | Override for self-hosted deployments. |
| `AXONPUSH_ENVIRONMENT` | (none) | Sent as the `X-Axonpush-Environment` header; must be within the API key's environment binding. |
| `AXONPUSH_TIMEOUT` | `30` | Total invocation timeout in seconds, including retries and response reading. |
| `AXONPUSH_MAX_RETRIES` | `3` | Additional attempts for eligible reads and writes with stable deduplication identities. Other mutations run once. |
| `AXONPUSH_FAIL_OPEN` | `true` | When true, publish failures are logged and swallowed. |

Polly handles eligible retries within the invocation deadline. Caller cancellation is preserved. See [transport behavior](../../docs/infrastructure-libraries.md) for retry safety and lifecycle details.

## What spans you get from Semantic Kernel

With the GenAI switch enabled, Semantic Kernel emits spans on these activity sources:

- `Microsoft.SemanticKernel` for kernel function invocations.
- `Microsoft.SemanticKernel.Connectors.OpenAI` and `Microsoft.SemanticKernel.Connectors.AzureOpenAI` for chat completion calls.
- Connector-specific sources for embeddings, image generation, and other AI services as they ship.

Spans carry the OpenTelemetry GenAI semantic-convention attributes: `gen_ai.system`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.response.finish_reasons`, and others. With the sensitive switch on they also carry prompts and completions. axonpush presents these spans as evidence alongside Python LangChain or TypeScript LangGraph activity.

## Sample app

[`samples/AgentRun`](samples/AgentRun) records a planner agent with a model call, a tool call and a failing sub-agent through `client.Agents` and `ILogger`. See [`samples/SemanticKernelChat`](samples/SemanticKernelChat) for an end-to-end console REPL with Azure OpenAI as the default backend and an inline `GetTime` kernel function for function-call spans.

## Telemetry is sent in full

axonpush stores telemetry in full, as sent. Neither exporter drops, previews or truncates content: messages, system instructions, tool definitions, tool arguments and results, and usage all pass through unchanged. Only credentials are masked as `[REDACTED]`, matching the server: secret-named keys (`authorization`, `cookie`, `password`, `secret`, `api_key`, `access_token`, `private_key` and similar, including dotted forms such as `http.request.header.authorization`), Bearer tokens, JWTs, `ak_` keys, PEM private keys, and the values of secret-looking URL query parameters (`token`, `code`, `signature`, `password` and similar). Other query parameters stay visible. `AxonPushTelemetryOptions.RedactKeys` adds extra key names to mask.

## Fail-open behaviour

By default the client treats AxonPush as a soft dependency. If a publish fails after retries, the exception is logged at warning level and the call returns a failed `PublishResult` without throwing. Set `AxonPushOptions.FailOpen = false` (or env `AXONPUSH_FAIL_OPEN=false`) to surface errors to the caller.

The OpenTelemetry exporter follows the same setting. When fail-open is on, `Export` returns `ExportResult.Success` even when individual spans could not be delivered, so the OpenTelemetry SDK never propagates the failure into user code.

## Cross-source correlation

Span payloads emitted by `AxonPush.Otel` use the same JSON shape as the Python (`axonpush`) and TypeScript (`@axonpush/sdk`) exporters. A Semantic Kernel chat completion span shows up in the AxonPush UI with the same schema as a LangChain run from Python or a Vercel AI middleware trace from Node. Trace and span identifiers are preserved, so spans emitted by multiple SDKs against the same workflow correlate naturally.

## License

MIT. See [LICENSE](LICENSE).

## Customer identity and request context

Identify profiles separately from request attribution. Use TypeScript `withContext`, Python `with_context`, or .NET `BeginContext` after authentication to link customer subjects to observations, diagnostic events and workflow cases. Capture context before queued jobs and restore it in the worker. Generated workflow publishing helpers accept the same scope; the deterministic verifier is unchanged.

See the [customer attribution guide](https://docs.axonpush.xyz/customer-attribution) for sync/async examples, explicit business reference mappings, OpenTelemetry integration, background work and local validation.
