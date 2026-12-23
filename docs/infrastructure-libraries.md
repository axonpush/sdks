# SDK infrastructure libraries

These transport behaviors ship in TypeScript SDK `0.0.15`, Python SDK `0.0.22` and .NET packages `0.0.9`.

TypeScript uses p-retry 7 and p-queue 9, preserving Node 20+ support. Python uses
Tenacity 9; .NET uses Polly 8. maxRetries still means additional attempts. Delays
include jitter with a 250ms base and 4s cap. Retry-After is respected within the
invocation budget. Event publishing generates a UUID once before retries when
no dedup key was supplied. Automatic retries are restricted to GET/HEAD reads and event/observation writes with stable identities; other mutations run once. Libraries cannot make other mutations idempotent.

The configured timeout covers an invocation including retries and response body.
TypeScript and async Python cancel at the total deadline. .NET passes a linked
deadline token through Polly and HttpClient, including injected clients. Sync
Python uses remaining-budget HTTPX timeouts and checks the absolute deadline
while reading response chunks. Cancellation is cooperative: a socket read may
return at its inactivity timeout before the next deadline checkpoint. No orphan
helper thread is created. Caller cancellation is never converted into fail-open.

Retry counts must be nonnegative integers; timeouts must be finite and
positive. TypeScript validates with Zod; Python uses existing Pydantic. Transport
calls copy rather than mutate caller argument objects.

## Background publishing

This section describes the unreleased versions under each package's `Unreleased`
changelog heading.

Background publishers collect events for up to 200ms and send at most 50 of them,
or about 1000 KiB, in one `POST /events/batch` request. A request carries one
environment, so events for different environments never share one. Every event has
a deduplication key before its first attempt, so a batch is safe to retry. The
server answers per event: events marked `retryable` are sent again, `rejected`
events are lost. When the server refuses a whole batch with 400, 413 or 422 it is
halved until the bad event is alone.

Two counters say what was lost, with the same meaning in every SDK. *Dropped*
events were never delivered because the queue was full or shutdown reached its
deadline. *Failed* events were refused, or axonpush could not be reached. Batches do
not use the client's fail-open setting, so an outage is counted. Both are reported
through the SDK logger, at most once every 10 seconds.

Flushing and closing are always bounded. A close that reaches its deadline cancels
the request in flight and counts everything unsent as dropped. A canceled request
may still have been stored, so that count is an upper bound.

| | Counters | Flush default | Close default |
|---|---|---|---|
| TypeScript `BackgroundPublisher` | `droppedCount`, `failedCount`, `stats()` on integrations | 5s | 2s |
| Go `LogHandler` | `Dropped()`, `Failed()` | 5s | 5s |
| .NET `AxonPushLoggerProvider` | `DroppedCount`, `FailedCount` | caller supplies it | 5s |

TypeScript synchronous submit with overflowPolicy="block" is deprecated and now
drops newest when full. submitAsync(params,{signal}) resolves true when admitted,
false when closed or waiting capacity is full, and rejects caller cancellation
while awaiting admission. Queue and waiter capacities each equal queueSize;
in-flight capacity is concurrency. Close drains within its budget, cancels active
work and counts abandoned records. Sync Python close retains a live worker handle
until its current bounded IO returns; async workers are canceled and awaited.

OTel registrations are scoped to provider identity and share the actual processor.
The final handle's shutdown releases registration, permitting reinitialization.
Conflicting credentials on one provider/endpoint/channel raise an explicit error.

Telemetry content is sent in full. There is no capture policy, preview or
length cap. Before telemetry leaves the process, both SDKs mask credentials only,
with the server's rules: secret-named keys, Bearer tokens, JWTs, `ak_` keys,
private keys and the values of secret-looking URL query parameters. The shared
vectors live in `contract/fixtures/credential-masking.json`.

## Resource and telemetry compatibility adapters

The Python resource facades now keep their synchronous compatibility behavior in
`tools/resource-facades/`. `tools/generate-resource-facades.py` uses the existing
openapi-python-client operation signatures to add every current parameter and
convert accepted string enums through the generated enum classes. It generates
both synchronous and asynchronous facades, preserving body builders and unwrapped
return values. It does not interpret OpenAPI schema types. Unsupported non-enum
query model shapes fail generation. Run it after regenerating the base client;
`tools/generate-operations.py` invokes it automatically. `bun run check:facades`
checks for drift in a temporary directory without modifying resource files. Signature and real
serialization tests verify both facades against that generated client.

TypeScript resources already use Hey API-generated parameter types. Their public
compatibility methods remain intact. The native GenAI helper resolves the official
OpenTelemetry `SpanKind.CLIENT` instead of confusing API and protobuf enum values.

Native OTLP already delegates serialization and batching to official exporters.
The legacy span exporters deliberately continue publishing `app.span` events, in
batches, instead of OTLP: switching those classes to OTLP would change routing, capture policy,
metadata, and event receipts. Their dictionary-shaped attributes are not OTLP
AnyValue messages. Python log, span-event, and span-link records now share the
legacy attribute compatibility adapter; the remaining per-language span mapping
is retained to preserve this wire contract. Legacy Python/TypeScript span kinds
now use OTLP protobuf values 1–5, matching .NET and the server OTLP normalizer,
instead of writing the zero-based language API enum directly.

## Loguru handler delegation

The Loguru sink now uses Loguru's supported `logging.Handler` adapter and the
existing `AxonPushLoggingHandler` for publishing, capture policy, recursion
filtering, flushing and shutdown. `logger.remove(handler_id)` drains and closes
the sink; it does not close the caller's AxonPush client. TRACE/custom-name
severity, bound/contextual extras and `framework=loguru` remain compatible.

Keep `logger.add(sink, serialize=True)`, as required by the existing factory.
The compatibility shim extracts only the original record message and origin
metadata from that envelope. It never forwards Loguru's formatted `text`, which
can include traceback locals with `diagnose=True`. The unstructured/default
formatter is unsupported and records without a valid envelope are dropped with
a warning. Enqueued records retain their original timestamp, thread and process.
An exact Loguru-shaped envelope cannot be distinguished from identical user text
passed directly to the sink; use the documented serialized logger path, which
wraps user JSON and preserves it as the message body.
