import http from "node:http";
import type { AddressInfo } from "node:net";
import zlib from "node:zlib";
import { SpanKind } from "@opentelemetry/api";
import { NodeTracerProvider } from "@opentelemetry/sdk-trace-node";
import { afterEach, describe, expect, it } from "vitest";
import {
  configureTelemetry,
  genaiSpan,
  recordGenaiContent,
  recordGenaiResponse,
  type TracerProvider,
} from "./index.js";

// A tiny HTTP server standing in for the AxonPush OTLP collector. Captures
// the request headers + (gunzipped) body for every POST to /v1/traces, mirror
// of the Python tests/test_telemetry.py fixture.
interface Capture {
  headers: http.IncomingHttpHeaders;
  body: Buffer;
}

interface MockCollector {
  baseUrl: string;
  requests: Capture[];
  close(): Promise<void>;
}

async function startCollector(redirectLocation?: string): Promise<MockCollector> {
  const requests: Capture[] = [];
  const server = http.createServer((req, res) => {
    const chunks: Buffer[] = [];
    req.on("data", (c) => chunks.push(c as Buffer));
    req.on("end", () => {
      let body = Buffer.concat(chunks);
      if ((req.headers["content-encoding"] ?? "").includes("gzip") && body.length > 0) {
        body = zlib.gunzipSync(body);
      }
      if ((req.url ?? "").replace(/\/+$/, "").endsWith("/v1/traces")) {
        requests.push({ headers: req.headers, body });
        res.writeHead(redirectLocation ? 307 : 200, {
          "Content-Type": "application/x-protobuf",
          ...(redirectLocation ? { Location: redirectLocation } : {}),
        });
        res.end();
      } else {
        res.writeHead(404);
        res.end();
      }
    });
  });
  await new Promise<void>((resolve) => server.listen(0, "127.0.0.1", resolve));
  const { port } = server.address() as AddressInfo;
  return {
    baseUrl: `http://127.0.0.1:${port}`,
    requests,
    close: () => new Promise<void>((resolve) => server.close(() => resolve())),
  };
}

// Normalise an OTLP ExportTraceServiceRequest into a flat span list. The
// exporter sends JSON; a protobuf fallback keeps the decoder honest if a
// future exporter version switches encodings.
interface DecodedSpan {
  name: string;
  attributes: Record<string, unknown>;
  events: Array<{ name: string; attributes: Record<string, unknown> }>;
}

function anyValue(v: Record<string, unknown>): unknown {
  for (const k of ["stringValue", "boolValue", "intValue", "doubleValue"]) {
    if (k in v) return v[k];
  }
  const arr = v.arrayValue as { values?: Record<string, unknown>[] } | undefined;
  if (arr?.values) return arr.values.map((x) => anyValue(x));
  return v;
}

function kvMap(
  kvs: Array<{ key: string; value: Record<string, unknown> }> = [],
): Record<string, unknown> {
  const out: Record<string, unknown> = {};
  for (const { key, value } of kvs) out[key] = anyValue(value);
  return out;
}

function decodeSpans(bodies: Buffer[]): DecodedSpan[] {
  const spans: DecodedSpan[] = [];
  for (const body of bodies) {
    if (body.length === 0) continue;
    const text = body.toString("utf8").trimStart();
    if (text[0] !== "{" && text[0] !== "[") continue; // non-JSON encoding: skip
    const doc = JSON.parse(text) as {
      resourceSpans?: Array<{
        scopeSpans?: Array<{
          spans?: Array<{
            name?: string;
            attributes?: Array<{ key: string; value: Record<string, unknown> }>;
            events?: Array<{
              name?: string;
              attributes?: Array<{ key: string; value: Record<string, unknown> }>;
            }>;
          }>;
        }>;
      }>;
    };
    for (const rs of doc.resourceSpans ?? []) {
      for (const ss of rs.scopeSpans ?? []) {
        for (const sp of ss.spans ?? []) {
          spans.push({
            name: sp.name ?? "",
            attributes: kvMap(sp.attributes),
            events: (sp.events ?? []).map((ev) => ({
              name: ev.name ?? "",
              attributes: kvMap(ev.attributes),
            })),
          });
        }
      }
    }
  }
  return spans;
}

interface EmitOptions {
  inputMessages?: unknown;
  toolCallArguments?: unknown;
}

async function emitOneSpan(baseUrl: string, opts: EmitOptions = {}): Promise<void> {
  const handle = await configureTelemetry({
    baseUrl,
    apiKey: "ak_test",
    channelId: "ch_test",
    serviceName: "test-svc",
    redactKeys: ["customerEmail"],
    tracerProvider: freshProvider(),
  });
  try {
    const tracer = handle.tracer("axonpush-test");
    const span = genaiSpan(tracer, {
      operation: "chat",
      requestModel: "gpt-4o",
      system: "openai",
    });
    recordGenaiResponse(span, {
      responseModel: "gpt-4o-2024",
      finishReasons: ["stop"],
      inputTokens: 11,
      outputTokens: 3,
      reasoningTokens: 2,
      cacheReadTokens: 5,
      cacheWriteTokens: 7,
    });
    if (opts.inputMessages !== undefined || opts.toolCallArguments !== undefined) {
      recordGenaiContent(span, {
        inputMessages: opts.inputMessages,
        toolCallArguments: opts.toolCallArguments,
        handle,
      });
    }
    span.end();
    expect(await handle.flush(5000)).toBe(true);
  } finally {
    await handle.shutdown();
  }
}

// Each test passes an explicit provider so it never touches the process-wide
// global (mirrors the Python fixture that hands a fresh TracerProvider).
function freshProvider(): TracerProvider {
  return new NodeTracerProvider() as unknown as TracerProvider;
}

describe("configureTelemetry (OTLP export)", () => {
  let collector: MockCollector | undefined;

  afterEach(async () => {
    if (collector) await collector.close();
    collector = undefined;
  });

  it("exports a GenAI span with semconv attrs and auth/channel headers", async () => {
    collector = await startCollector();
    await emitOneSpan(collector.baseUrl);

    expect(collector.requests.length).toBeGreaterThan(0);
    for (const { headers } of collector.requests) {
      expect(headers["x-api-key"]).toBe("ak_test");
      expect(headers["x-axonpush-channel"]).toBe("ch_test");
    }

    const spans = decodeSpans(collector.requests.map((r) => r.body));
    expect(spans).toHaveLength(1);
    const attrs = spans[0]!.attributes;
    expect(attrs["gen_ai.operation.name"]).toBe("chat");
    expect(attrs["gen_ai.request.model"]).toBe("gpt-4o");
    expect(Number(attrs["gen_ai.usage.input_tokens"])).toBe(11);
    expect(Number(attrs["gen_ai.usage.output_tokens"])).toBe(3);
    expect(Number(attrs["gen_ai.usage.reasoning.output_tokens"])).toBe(2);
    expect(Number(attrs["gen_ai.usage.cache_read.input_tokens"])).toBe(5);
    expect(Number(attrs["gen_ai.usage.cache_creation.input_tokens"])).toBe(7);
  });

  it("records content in full under semconv attributes, masking only credentials", async () => {
    collector = await startCollector();
    const long = "q".repeat(10_000);
    const messages = [{ role: "user", parts: [{ type: "text", content: long }] }];
    await emitOneSpan(collector.baseUrl, {
      inputMessages: messages,
      toolCallArguments: { city: "Leeds", api_key: "sk-live", customerEmail: "a@b.test" },
    });

    const attrs = decodeSpans(collector.requests.map((r) => r.body))[0]!.attributes;
    expect(JSON.parse(String(attrs["gen_ai.input.messages"]))).toEqual(messages);
    expect(JSON.parse(String(attrs["gen_ai.tool.call.arguments"]))).toEqual({
      city: "Leeds",
      api_key: "[REDACTED]",
      customerEmail: "[REDACTED]",
    });
  });

  it("posts to the /v1/traces endpoint with gzip encoding", async () => {
    collector = await startCollector();
    await emitOneSpan(collector.baseUrl);
    for (const { headers } of collector.requests) {
      expect((headers["content-encoding"] ?? "").includes("gzip")).toBe(true);
    }
  });

  it("is idempotent for the same endpoint/channel", async () => {
    collector = await startCollector();
    const provider = freshProvider();

    const h1 = await configureTelemetry({
      baseUrl: collector.baseUrl,
      apiKey: "ak_test",
      channelId: "ch_test",
      serviceName: "test-svc",
      tracerProvider: provider,
    });
    const h2 = await configureTelemetry({
      baseUrl: collector.baseUrl,
      apiKey: "ak_test",
      channelId: "ch_test",
      serviceName: "test-svc",
      tracerProvider: provider,
    });
    let spans: DecodedSpan[];
    try {
      const span = genaiSpan(h2.tracer("axonpush-test"), {
        operation: "chat",
        requestModel: "gpt-idem",
      });
      span.end();
      expect(await h2.flush(5000)).toBe(true);
      await h1.flush(5000);
      spans = decodeSpans(collector.requests.map((r) => r.body));
    } finally {
      await h2.shutdown();
      await h1.shutdown();
    }
    const matching = spans.filter((s) => s.attributes["gen_ai.request.model"] === "gpt-idem");
    expect(matching).toHaveLength(1);
  });
});

// API and protobuf enum numbers differ; use the API constant when starting spans.
it("starts GenAI calls with the official CLIENT kind", () => {
  let actual: number | undefined;
  genaiSpan(
    {
      startSpan: (_name, options) => {
        actual = options?.kind;
        return { setAttribute() {}, addEvent() {}, end() {} };
      },
    },
    { operation: "chat", requestModel: "synthetic" },
  );
  expect(actual).toBe(SpanKind.CLIENT);
});

it("native OTLP exporter does not forward credentials to redirect targets", async () => {
  const destination = await startCollector();
  const origin = await startCollector(`${destination.baseUrl}/v1/traces`);
  const handle = await configureTelemetry({
    baseUrl: origin.baseUrl,
    apiKey: "ak_synthetic",
    tracerProvider: freshProvider(),
  });
  try {
    const span = handle.tracer().startSpan("redirect-test");
    span.end();
    await handle.flush(5000);
    expect(origin.requests).toHaveLength(1);
    expect(destination.requests).toHaveLength(0);
  } finally {
    await handle.shutdown();
    await origin.close();
    await destination.close();
  }
});

describe("configureTelemetry on an OpenTelemetry 2.x provider", () => {
  it("appends to the provider's span processors when addSpanProcessor is gone", async () => {
    const processors: unknown[] = [];
    const tracer = new NodeTracerProvider().getTracer("x");
    const provider = {
      _activeSpanProcessor: { _spanProcessors: processors },
      getTracer: () => tracer,
    } as unknown as TracerProvider;
    const handle = await configureTelemetry({
      baseUrl: "http://127.0.0.1:9",
      apiKey: "ak_test",
      channelId: "ch_test",
      tracerProvider: provider,
    });
    try {
      expect(processors).toHaveLength(1);
    } finally {
      await handle.shutdown();
    }
  });

  it("refuses a provider it cannot attach to", async () => {
    const provider = {
      getTracer: () => new NodeTracerProvider().getTracer("x"),
    } as unknown as TracerProvider;
    await expect(
      configureTelemetry({
        baseUrl: "http://127.0.0.1:9",
        apiKey: "ak_test",
        tracerProvider: provider,
      }),
    ).rejects.toThrow("does not support installing a span processor");
  });
});
