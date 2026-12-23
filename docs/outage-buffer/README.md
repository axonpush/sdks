# Keep traces and logs through a long outage

Exporters inside an app give up after seconds. To keep telemetry while axonpush, or the network to it, is down for hours, run an [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) next to the app. It stores traces and logs on disk and sends them when the connection is back. It takes OTLP over HTTP or gRPC, so it works with any OpenTelemetry OTLP exporter and needs no axonpush SDK.

```
app  ->  Collector (127.0.0.1:4318 HTTP, 4317 gRPC)  ->  Caddy (127.0.0.1:4319)  ->  axonpush
         disk queue                                      turns 520-530 into 503
```

This covers OTLP traces and logs. Events sent with `client.events.publish` do not pass through the Collector.

## Why Caddy is there

The Collector retries 429, 502, 503, 504 and connection failures. It **discards** data on any other error, including the 520 to 530 codes that Cloudflare sends when it cannot reach the server behind it. The Collector has no setting for this ([open issue](https://github.com/open-telemetry/opentelemetry-collector/issues/15382)). In our test it lost everything sent during a 530 outage.

You can leave Caddy out, and set `endpoint` to the axonpush URL, only if nothing on the way answers with 520 to 530. If you run axonpush yourself behind a proxy that can change status codes, answering 503 there also works.

## Set it up

You need the `contrib` build of the Collector (the core build has no `file_storage`) and Caddy 2. The files are [`collector.yaml`](collector.yaml) and [`Caddyfile`](Caddyfile).

1. Create a folder on a disk that survives restarts, readable only by the user that runs the Collector. The Collector does not start if the folder is missing or not writable.

   ```sh
   sudo install -d -m 700 -o otelcol-contrib -g otelcol-contrib /var/lib/axonpush-buffer
   ```

   `otelcol-contrib` is the user that the Linux packages of the contrib build create. If your Collector runs as another user, name that one.

   In a container, mount a persistent volume there. A buffer inside the container is lost with it.

2. Give both processes their environment, from your secret store where possible:

   | Variable | Used by | Value |
   |---|---|---|
   | `AXONPUSH_BASE_URL` | Caddy | Your axonpush API URL, without a path |
   | `AXONPUSH_API_KEY` | Collector | An axonpush API key with the `events:publish` scope, not a `pt_` token |
   | `AXONPUSH_CHANNEL_ID` | Collector | Optional. The channel to send to, see [below](#choose-the-channel-and-environment) |
   | `AXONPUSH_ENVIRONMENT` | Collector | Optional. The environment to send to |
   | `AXONPUSH_BUFFER_DIR` | Collector | The folder from step 1 |

3. Start both under your service manager so they restart on failure:

   ```sh
   caddy run --config Caddyfile
   otelcol-contrib --config collector.yaml
   ```

   Both listen on `127.0.0.1` only. Containers must share a network namespace, as in one Kubernetes pod.

4. Point the app at the Collector:

   ```sh
   OTEL_EXPORTER_OTLP_ENDPOINT=http://127.0.0.1:4318
   OTEL_EXPORTER_OTLP_TIMEOUT=60
   OTEL_BSP_MAX_QUEUE_SIZE=20000
   OTEL_BLRP_MAX_QUEUE_SIZE=20000
   ```

   The last three let the app wait while the Collector restarts. The timeout is in seconds for Python; some other languages use milliseconds. An endpoint set in code overrides the variable.

   For an exporter that uses gRPC, set the endpoint to `http://127.0.0.1:4317`.

   With the axonpush Python SDK, pass the address to `configure_telemetry` only. Leave `AXONPUSH_BASE_URL` as it is in the app, because the rest of the SDK does not go through the Collector:

   ```python
   configure_telemetry(
       base_url="http://127.0.0.1:4318",
       timeout=60,
       max_queue_size=20000,
   )
   ```

## Choose the channel and environment

The Collector does **not** pass on the headers your app sends. The API key, `X-Axonpush-Channel` and `X-Axonpush-Environment` that reach axonpush are the ones in `collector.yaml`. `channel_id` in `configure_telemetry`, and headers in `OTEL_EXPORTER_OTLP_HEADERS`, have no effect behind it.

- **Channel:** set `AXONPUSH_CHANNEL_ID` for the Collector. Without it, data goes to the `otlp-traces` and `otlp-logs` channels of the app the key belongs to, or of an app named `OTLP` if the key covers the whole organization.
- **Environment:** set `AXONPUSH_ENVIRONMENT` for the Collector, or leave it empty and set the resource attribute in each app, for example `OTEL_RESOURCE_ATTRIBUTES=deployment.environment.name=staging`. The attribute counts only if the key is not bound to an environment and the variable is empty. `configure_telemetry(environment=...)` sets the attribute only when it creates the tracer provider, not on one your app already has.
- A channel or environment that the key may not use is refused, and the Collector discards refused data. Check that data arrives before you rely on the buffer.

One Collector with this file sends everything to one channel. Apps that need different channels each need their own Collector, with its own folder and its own ports. That includes port 8888, where a Collector serves its own metrics: a second one does not start while the first holds it. Turn it off there with `--set service::telemetry::metrics::level=none`.

## Size the disk

```
bytes per signal = items per second x average item size x outage in seconds
```

At 10 spans per second and 2 KB per span, seven hours is about 500 MB. Prompts and completions make spans much larger, so measure yours.

- `queue_size` is the limit per signal, in bytes. Traces and logs each have their own queue. The default here is 1 GB each.
- Keep free disk of at least **twice** `queue_size` for each signal, so 4 GB with these settings. The files were up to 1.5 times the data in our tests, and they do not shrink afterwards. The space is used again.
- When a queue is full, new data is refused and the oldest is kept. The app's exporter retries until its timeout, then drops it.
- Never let the disk itself fill up. The Collector then cannot remove what it has sent, loses data it had stored, and stays stuck after axonpush is back until space is freed.

## Know when it loses data

Alert on these Collector log lines:

| Log line | Meaning |
|---|---|
| `Rejecting data` with `sending queue is full` | The outage is longer than the buffer |
| `no space left on device` | Free disk space now |
| `not retryable error` | axonpush refused the data, for example a wrong API key. It is not kept |
| `Dropping data` with `interrupted due to shutdown` | Harmless. The data is still on disk and is sent after the restart |

Two more limits:

- `max_elapsed_time` is how long one batch is retried once its turn comes. The Collector's default is five minutes, which loses about ten batches per signal every five minutes. This recipe uses 24 hours.
- If axonpush stored a batch but the answer got lost, the Collector sends the batch again, so the server receives it twice with the same ids.

## What was tested

Collector 0.167.0 and Caddy 2.11.9, both built from source, with the two files in this folder and shorter retry intervals. A Python app sent traces and logs to a local test server, about 100 of each per second unless noted. Every span and log id was compared.

| Case | Lost |
|---|---|
| 530 for 30 s, Collector stopped and restarted midway | 0 of 3,926 spans, 0 of 3,926 logs |
| The same, app sending over gRPC | 0 of 3,883 and 0 of 3,883 |
| The same, Collector killed with `SIGKILL` | 0 of 4,118 and 0 of 4,118 |
| Server not listening for 30 s, Collector restarted | 0 of 4,156 and 0 of 4,156 |
| Server accepts connections but never answers, Collector restarted | 0 of 5,031 and 0 of 5,031 |
| 530 for 30 s with 20 KB items, Collector restarted just before recovery with 263 MB of queue files | 0 of 8,236 and 0 of 8,236 |
| 530 for 30 s **without Caddy** | 2,796 of 4,229 and 2,786 of 4,229 |

None of these runs produced duplicates. When the server stored data but answered 504, it received some items more than once. The channel and environment headers set for the Collector reached the server on every request, and one 30 MB batch got through over both HTTP and gRPC.

The outages lasted 30 to 40 seconds, not hours. Not tested: a real seven hour outage, a full 1 GB queue, the released binaries, power loss, Windows, and a real axonpush server or Cloudflare. Rehearse it once in your own setup: block the connection for an hour, then compare counts.
