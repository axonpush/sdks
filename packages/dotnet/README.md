# axonpush for .NET

[axonpush](https://axonpush.xyz) is AI agent tracing and LLM observability built on OpenTelemetry. Send OpenTelemetry traces from any agent and axonpush keeps every run whole: model calls, tool calls, hand-offs and cost in one trace, with the run's logs and errors linked to it. The same traces are what axonpush turns into de-identified training datasets you own, with lineage back to the source runs. When an agent claims it did something, outcome checks verify the claim against your system of record and alert on a mismatch.

Three NuGet packages cover the tracing side in .NET:

| Package | What it does |
| --- | --- |
| `AxonPush` | Client for the axonpush API. Publishes events that join the active `Activity`'s trace, records agent runs (`client.Agents`), sends `ILogger` records as logs on the current span, and reads traces and errors back. Also carries the outcome check (workflow) and workspace operations. |
| `AxonPush.Otel` | OpenTelemetry export. `AxonPushTelemetry.ConfigureTelemetry` / `AddAxonPushTelemetry` send GenAI spans as OTLP, with `GenAi` helpers for model-call spans. Also contains the older event-model span exporter (`AddAxonPushExporter`). |
| `AxonPush.SemanticKernel` | One call that turns on Semantic Kernel's GenAI diagnostics and exports its spans to axonpush. |

Targets `net8.0` and above.

## Install

```bash
dotnet add package AxonPush.Otel            # OpenTelemetry export, brings in AxonPush
dotnet add package AxonPush                 # client only: events, agent runs, ILogger, traces, workflows
dotnet add package AxonPush.SemanticKernel  # Semantic Kernel
```

## Quickstart: your first trace

Set an API key and the channel the trace should land in:

```bash
export AXONPUSH_API_KEY=ak_...
export AXONPUSH_CHANNEL_ID=...   # channel UUID
```

Then configure OpenTelemetry export once at startup and wrap your model calls in GenAI spans. Events you publish inside an `Activity` join its trace, so a tool call shows up in the same run as the model call around it.

```csharp
using System.Diagnostics;
using AxonPush;
using AxonPush.Events;
using AxonPush.Otel.Telemetry;

using var telemetry = AxonPushTelemetry.ConfigureTelemetry(o =>
{
    o.ServiceName = "support-agent";
    o.Environment = "production";
});
using var client = new AxonPushClient(AxonPushOptions.FromEnvironment());
var source = new ActivitySource("axonpush");

using (var run = source.StartActivity("invoke_agent support-agent"))
{
    using (var span = GenAi.StartSpan(source, operation: "chat", requestModel: "gpt-4o", system: "openai"))
    {
        // ... call the model ...
        GenAi.RecordResponse(span, responseModel: "gpt-4o", inputTokens: 12, outputTokens: 48);
    }

    await client.Events.PublishAsync(new PublishRequest
    {
        Identifier = "lookup_order",
        Payload = new { order_id = "o_42" },
        AgentName = "support-agent",
        EventType = EventType.AgentToolCallStart,
    });
}

telemetry.Flush();
```

Open the trace in the axonpush dashboard, or read it back with [`client.Traces`](#reading-traces-and-errors). If you would rather not manage spans yourself, [`client.Agents`](#agent-runs) records a whole run, and the [Semantic Kernel](#semantic-kernel) package wires everything in one call.

## Tracing

### OpenTelemetry-native telemetry

`AxonPush.Otel.Telemetry` ships GenAI spans as real OTLP over HTTP to `{BaseUrl}/v1/traces`, routed by the `X-Axonpush-Channel` header and authenticated by `X-API-Key`. Spans follow the OpenTelemetry GenAI semantic conventions (`gen_ai.*`), so they are portable to any OTLP backend, not just axonpush. This is the recommended way to send traces. It uses the standard `OpenTelemetry.Exporter.OpenTelemetryProtocol` exporter, batched and non-blocking.

Config resolves from the options callback, then the matching `AXONPUSH_BASE_URL` / `AXONPUSH_API_KEY` / `AXONPUSH_CHANNEL_ID` / `AXONPUSH_ENVIRONMENT` environment variable (or `IConfiguration` when you pass one). `ServiceName` falls back to `OTEL_SERVICE_NAME`, then the entry assembly name. Spans are collected from the `ActivitySource` names in `SourceNames` (default `"axonpush"`).

When the app already owns a `TracerProvider`, add the export to its builder with `AddAxonPushTelemetry`, so the app keeps its own instrumentation and only gains the axonpush exporter:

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

Wrap a model call in a GenAI span with the `GenAi` helpers. `StartSpan` opens a CLIENT activity on your `ActivitySource`, under the current `Activity` when there is one:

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

`StartSpan` also takes `agentName`, recorded as `gen_ai.agent.name`. `RecordContent` sets the GenAI semantic-convention attributes `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions`, `gen_ai.tool.definitions`, `gen_ai.tool.call.arguments` and `gen_ai.tool.call.result`. Strings are recorded as given and structured values are JSON-serialised. `RecordResponse` records usage as `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.usage.reasoning.output_tokens`, `gen_ai.usage.cache_read.input_tokens` and `gen_ai.usage.cache_creation.input_tokens`.

On serverless hosts (AWS Lambda and similar) the batch processor's exit flush is unreliable because the container is frozen between invocations. Call `handle.Flush(timeoutMs)` at the end of each invocation; `handle.Dispose()` flushes and tears down the provider when the handle owns it (it is a no-op when the app owns the provider via `AddAxonPushTelemetry`).

### Publishing events

`client.Events.PublishAsync` sends one event. Use it for tool calls, hand-offs and application events that are not already spans.

```csharp
using AxonPush;
using AxonPush.Events;

using var client = new AxonPushClient(AxonPushOptions.FromEnvironment());

var result = await client.Events.PublishAsync(new PublishRequest
{
    Identifier = "web_search",
    Payload = new { query = "flights to Leeds" },
    AgentName = "researcher",
    EventType = EventType.AgentToolCallStart,
});
```

`AgentName` is sent as `gen_ai.agent.name`, so the event is grouped under that agent; `AgentId` is a separate optional id. `ChannelId` is optional: it falls back to `AxonPushOptions.ChannelId` (`AXONPUSH_CHANNEL_ID`), then to the organization's default channel. `EventType` defaults to `app.span`.

Published events always carry W3C trace and span ids. Without an explicit `TraceId` they join the active `Activity` (OpenTelemetry span): logs (`app.log`, `agent.log`) take its span id and other events become its children. With no `Activity` a fresh 32-hex trace id is minted. Pass `TraceId`, `SpanId` and `ParentSpanId` to place an event yourself, or `ParentEventId` to model a hand-off.

### Agent runs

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

### Logging (`ILogger`)

`AddAxonPush()` on `ILoggingBuilder` sends `Microsoft.Extensions.Logging` records as `app.log` events. Each record carries its level (as OTel severity), formatted message, message template, structured state, scope values and exception (`exception.type`, `exception.message`, `exception.stacktrace`). Records logged inside an `Activity` or OpenTelemetry span take its trace and span ids, so they appear on that span in the trace view. Logging never waits on the network: records are buffered and sent in the background, up to 50 per request, at most `FlushInterval` (200 ms) after they were logged.

`AxonPushLoggerProvider.DroppedCount` counts records that were never delivered because the queue was full or the provider was disposed first. `FailedCount` counts records axonpush refused or could not be reached for. Disposal waits at most `ShutdownTimeout` (5 s), then cancels the request in flight and counts the rest as dropped.

```csharp
using AxonPush.Logging;

builder.Logging.AddAxonPush(o => o.MinimumLevel = LogLevel.Information);

logger.LogError(ex, "Charge {ChargeId} failed", chargeId);
```

`AddAxonPush()` uses the `AxonPushClient` registered in DI, or builds one from the `AXONPUSH_*` environment variables. Pass a client explicitly with `AddAxonPush(client, ...)`. Options: `ChannelId`, `AgentId`, `MinimumLevel`, `EventType` (`app.log` or `agent.log`), `QueueCapacity`, `ShutdownTimeout`, `IncludeScopes`. Call `FlushAsync` on the `AxonPushLoggerProvider` before a serverless invocation ends.

### Semantic Kernel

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
3. Attaches the axonpush event-model span exporter, batched in the background.

With the GenAI switch enabled, Semantic Kernel emits spans on these activity sources:

- `Microsoft.SemanticKernel` for kernel function invocations.
- `Microsoft.SemanticKernel.Connectors.OpenAI` and `Microsoft.SemanticKernel.Connectors.AzureOpenAI` for chat completion calls.
- Connector-specific sources for embeddings, image generation, and other AI services as they ship.

Spans carry the OpenTelemetry GenAI semantic-convention attributes: `gen_ai.system`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.response.finish_reasons`, and others, plus prompts and completions. See [`samples/SemanticKernelChat`](samples/SemanticKernelChat) for an end-to-end console REPL with Azure OpenAI as the default backend and an inline `GetTime` kernel function for function-call spans.

### Event-model span exporter

`AddAxonPushExporter` sends spans from any `ActivitySource` through the events API instead of OTLP:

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

The exporter is a plain `BaseExporter<Activity>`. `AddAxonPushExporter` wraps it in a `BatchActivityExportProcessor` with sensible defaults. `ChannelId` is optional and falls back to the client's `ChannelId`, then to the organization's default channel. Trace and span ids are preserved, so spans emitted by several SDKs against the same trace line up.

### Which should I use

`AxonPush.Otel.Telemetry` (OTLP) is the recommended way to send traces. The event-model exporter (`AxonPushSpanExporter` / `AddAxonPushExporter`, which maps `Activity` objects to `/event` payloads) still works and is kept for compatibility: keep it if you already depend on channel fan-out on the events plane, otherwise use `AxonPush.Otel.Telemetry`. Traces from both land in the same trace views (`GET /traces`); the server reconciles them, so you can migrate call sites one at a time without a gap in your traces.

### Telemetry is sent in full

axonpush stores telemetry in full, as sent. Neither exporter drops, previews or truncates content: messages, system instructions, tool definitions, tool arguments and results, and usage all pass through unchanged. Only credentials are masked as `[REDACTED]`, matching the server: secret-named keys (`authorization`, `cookie`, `password`, `secret`, `api_key`, `access_token`, `private_key` and similar, including dotted forms such as `http.request.header.authorization`), Bearer tokens, JWTs, `ak_` keys, PEM private keys, and the values of secret-looking URL query parameters (`token`, `code`, `signature`, `password` and similar). Other query parameters stay visible. `AxonPushTelemetryOptions.RedactKeys` adds extra key names to mask.

## Reading traces and errors

`client.Traces` and `client.Errors` read what was ingested, with the same filters as the API and the Python and TypeScript SDKs. List filters such as `agent` or `model` take several values.

```csharp
var traces = await client.Traces.ListAsync(agent: new[] { "planner" }, errorsOnly: true, limit: 20);
var trace = await client.Traces.GetAsync(traces!.Traces![0].TraceId);
var issues = await client.Errors.ListAsync(status: "unresolved", q: "timeout");
var samples = await client.Errors.EventsAsync(issues!.Issues![0].Fingerprint);
```

`Traces.GroupsAsync` / `GroupMembersAsync` group traces by agent, client, user or operation result. `Errors.TriageAsync` resolves, ignores or assigns an issue.

## Dataset exports

Dataset exports turn chosen runs into de-identified training datasets you own, with lineage back to the source traces. They are built from the traces these packages send; the SDK itself does not wrap the dataset export API yet.

## Outcome checks

Outcome checks verify an agent's claimed result against the system of record and alert on a mismatch. A workflow contract declares what should have happened, your systems send the facts they observe, and each case is evaluated against the contract.

### Workflow deployments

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

### Workspace operations

The SDK provides typed workspace authoring, immutable revisions, pinned templates,
metadata-only observation ingestion/receipts and exact activity queries. See the
[shared operations contract](../../AGENT_OPERATIONS.md) for schemas, access,
privacy, lifecycle alerts and pilot verification.

## Configuration

### Authentication

`ApiKey` accepts two ingest credentials, and the client picks the header by prefix:

| Credential | Prefix | Use |
| --- | --- | --- |
| API key | `ak_` | Server-side ingestion and management, scoped per key. |
| Public ingest token | `pt_` | Browser and untrusted clients. Publish-only, safe to ship in a frontend. Sent as `X-Public-Token`. |

### Environment variables

`new AxonPushClient(options)` uses the options you pass. Build them with `AxonPushOptions.FromEnvironment()` (optionally from an `IConfiguration`) to read the variables below; the `ILogger` provider, `AddAxonPushExporter` and the Semantic Kernel helper do this for you.

| Variable | Default | Notes |
| --- | --- | --- |
| `AXONPUSH_API_KEY` | required | API key or public ingest token. |
| `AXONPUSH_CHANNEL_ID` | (none) | Default channel for published events. Without it, events go to the organization's default channel. |
| `AXONPUSH_TENANT_ID` | (none) | Optional organization id sent as `x-tenant-id`. API keys already name their organization; a mismatched value makes control-plane calls fail with 409. |
| `AXONPUSH_BASE_URL` | `https://api.axonpush.xyz` | Override for self-hosted deployments. |
| `AXONPUSH_ENVIRONMENT` | (none) | Sent as the `X-Axonpush-Environment` header; must be within the API key's environment binding. |
| `AXONPUSH_TIMEOUT` | `30` | Total invocation timeout in seconds, including retries and response reading. |
| `AXONPUSH_MAX_RETRIES` | `3` | Additional attempts for eligible reads and writes with stable deduplication identities. Other mutations run once. |
| `AXONPUSH_FAIL_OPEN` | `true` | When true, publish failures are logged and swallowed. |

Polly handles eligible retries within the invocation deadline. Caller cancellation is preserved. See [transport behavior](../../docs/infrastructure-libraries.md) for retry safety and lifecycle details.

### Fail-open behaviour

By default the client treats axonpush as a soft dependency. If a publish fails after retries, the exception is logged at warning level and the call returns a failed `PublishResult` without throwing. Set `AxonPushOptions.FailOpen = false` (or env `AXONPUSH_FAIL_OPEN=false`) to surface errors to the caller. Typed control-plane calls (`Traces`, `Errors`, `Workflows`, `Workspaces` and similar) never fail open and throw `AxonPushException`.

The event-model span exporter never throws into user code: spans go out up to 50 per request, spans that could not be delivered are logged and counted in `AxonPushSpanExporter.FailedCount`, and the export is reported to the OpenTelemetry SDK as failed.

### Customer identity and request context

Identify profiles separately from request attribution. Use .NET `BeginContext` (TypeScript `withContext`, Python `with_context`) after authentication to link customer subjects to observations, diagnostic events and workflow cases. Capture context before queued jobs and restore it in the worker. Generated workflow publishing helpers accept the same scope; the deterministic verifier is unchanged.

See the [customer attribution guide](https://docs.axonpush.xyz/customer-attribution) for sync/async examples, explicit business reference mappings, OpenTelemetry integration, background work and local validation.

## Errors

`AxonPushException` carries the API's explanation. The API answers with RFC 9457 problem details; `Detail` holds its `detail`, `Errors` lists the failing fields (`AxonPushFieldError` with `Location` and `Message`), and the message ends with them, such as `validation failed: body.name: expected length >= 1`. `StatusCode` and the raw `ResponseBody` are kept too.

```csharp
try
{
    await client.Workflows.DeploymentsAsync("my-workspace", environment: "dev");
}
catch (AxonPushException ex)
{
    Console.Error.WriteLine($"{(int?)ex.StatusCode} {ex.Detail}");
    foreach (var e in ex.Errors) Console.Error.WriteLine($"{e.Location}: {e.Message}");
}
```

## Samples

[`samples/AgentRun`](samples/AgentRun) records a planner agent with a model call, a tool call and a failing sub-agent through `client.Agents` and `ILogger`. [`samples/SemanticKernelChat`](samples/SemanticKernelChat) is a Semantic Kernel console REPL.

## License

MIT. See [LICENSE](LICENSE).
