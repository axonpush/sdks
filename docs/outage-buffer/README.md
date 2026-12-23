# Keep traces and logs through a long outage

Exporters inside an app give up after seconds. To keep telemetry while axonpush, or the network to it, is down for hours, run an [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) next to the app. It stores traces and logs on disk and sends them when the connection is back. It works with any OpenTelemetry exporter and needs no axonpush SDK.

```
app  ->  Collector (127.0.0.1:4318)  ->  Caddy (127.0.0.1:4319)  ->  axonpush
         disk queue                      turns 520-530 into 503
```

This covers OTLP traces and logs. Events sent with `client.events.publish` do not pass through the Collector.

## Why Caddy is there

The Collector retries 429, 502, 503, 504 and connection failures. It **discards** data on any other error, including the 520 to 530 codes that Cloudflare sends when it cannot reach the server behind it. The Collector has no setting for this ([open issue](https://github.com/open-telemetry/opentelemetry-collector/issues/15382)). In our test it lost everything sent during a 530 outage.

You can leave Caddy out, and set `endpoint` to the axonpush URL, only if nothing on the way answers with 520 to 530. If you run axonpush yourself behind a proxy that can change status codes, answering 503 there also works.

## Set it up

You need the `contrib` build of the Collector (the core build has no `file_storage`) and Caddy 2. The files are [`collector.yaml`](collector.yaml) and [`Caddyfile`](Caddyfile).

1. Create a folder on a disk that survives restarts, readable only by the user that runs the Collector. The Collector does not start if the folder is missing or not writable.

   ```sh
   sudo install -d -m 700 -o otelcol -g otelcol /var/lib/axonpush-buffer
   ```

   In a container, mount a persistent volume there. A buffer inside the container is lost with it.

2. Give both processes their environment, from your secret store where possible:

   | Variable | Used by | Value |
   |---|---|---|
   | `AXONPUSH_BASE_URL` | Caddy | Your axonpush API URL, without a path |
   | `AXONPUSH_API_KEY` | Collector | An axonpush API key |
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
| 530 for 30 s, Collector stopped and restarted midway | 0 of 4,218 spans, 0 of 4,218 logs |
| The same, Collector killed with `SIGKILL` | 0 of 4,223 and 0 of 4,223 |
| Server not listening for 30 s, Collector restarted | 0 of 4,242 and 0 of 4,242 |
| Server accepts connections but never answers, Collector restarted | 0 of 4,976 and 0 of 4,976 |
| 280 MB buffered, Collector restarted | 0 of 7,994 and 0 of 7,994 |
| 530 for 30 s **without Caddy** | 2,737 of 4,227 and 2,739 of 4,227 |

None of these runs produced duplicates. When the server stored data but answered 504, it received some items more than once.

The outages lasted 30 to 40 seconds, not hours. Not tested: a real seven hour outage, a full 1 GB queue, the released binaries, power loss, Windows, and a real axonpush server or Cloudflare. Rehearse it once in your own setup: block the connection for an hour, then compare counts.
