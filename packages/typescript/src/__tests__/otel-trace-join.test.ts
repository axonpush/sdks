import { context, trace } from "@opentelemetry/api";
import { NodeTracerProvider } from "@opentelemetry/sdk-trace-node";
import { afterAll, beforeAll, describe, expect, it, vi } from "vitest";
import type { AxonPush } from "../client.js";
import { createAxonPushWinstonTransport } from "../integrations/winston.js";
import type { ResourceClient } from "../resources/_client.js";
import { EventsResource, type PublishParams } from "../resources/events.js";
import { activeOtelSpan, getOrCreateTrace, logTraceIds, withTrace } from "../tracing.js";

vi.mock("../_internal/api/sdk.gen.js", () => ({ createEvent: vi.fn(), eventsSearch: vi.fn() }));

let provider: NodeTracerProvider;

beforeAll(() => {
  provider = new NodeTracerProvider();
  provider.register();
});

afterAll(async () => {
  await provider.shutdown();
  trace.disable();
  context.disable();
});

function eventsClient() {
  const bodies: Record<string, unknown>[] = [];
  const client = {
    getOrCreateTrace: (seed?: string) =>
      seed ? { traceId: seed, nextSpanId: () => "0000000000000001" } : getOrCreateTrace(),
    invoke: async (_op: unknown, args: { body: Record<string, unknown> }) => {
      bodies.push(args.body);
      return {};
    },
  } as unknown as ResourceClient;
  return { events: new EventsResource(client), bodies };
}

function inSpan<T>(fn: (ids: { traceId: string; spanId: string }) => Promise<T>): Promise<T> {
  const span = provider.getTracer("t").startSpan("op");
  const ids = span.spanContext();
  return context
    .with(trace.setSpan(context.active(), span), () => fn(ids))
    .finally(() => span.end());
}

describe("joining the active OpenTelemetry span", () => {
  it("reads nothing when no span is active", () => {
    expect(activeOtelSpan()).toBeUndefined();
  });

  it("publish joins the span's trace and nests under it", async () => {
    const { events, bodies } = eventsClient();
    await inSpan(async (ids) => {
      await events.publish({ identifier: "e", payload: {}, channelId: "c" });
      expect(bodies[0]).toMatchObject({ traceId: ids.traceId, parentSpanId: ids.spanId });
    });
  });

  it("an explicit traceId or bound trace wins over the span", async () => {
    const { events, bodies } = eventsClient();
    await inSpan(async (ids) => {
      await events.publish({
        identifier: "e",
        payload: {},
        channelId: "c",
        traceId: "a".repeat(32),
      });
      await withTrace("b".repeat(32), () =>
        events.publish({ identifier: "e", payload: {}, channelId: "c" }),
      );
      expect(bodies[0]).toMatchObject({ traceId: "a".repeat(32) });
      expect(bodies[0]?.parentSpanId).toBeUndefined();
      expect(bodies[1]).toMatchObject({ traceId: "b".repeat(32) });
      expect(bodies[1]?.parentSpanId).not.toBe(ids.spanId);
    });
  });

  it("agentName is sent as gen_ai.agent.name", async () => {
    const { events, bodies } = eventsClient();
    await events.publish({ identifier: "e", payload: {}, channelId: "c", agentName: "planner" });
    expect(bodies[0]?.metadata).toMatchObject({ "gen_ai.agent.name": "planner" });
  });

  it("log records take the active span's ids, and get a fresh trace each outside one", async () => {
    await inSpan(async (ids) => {
      expect(logTraceIds()).toEqual({ traceId: ids.traceId, spanId: ids.spanId });
    });
    expect(logTraceIds().traceId).not.toBe(logTraceIds().traceId);
    expect(logTraceIds("c".repeat(32)).traceId).toBe("c".repeat(32));
  });

  it("the winston transport stamps each record with the span it was logged in", async () => {
    const published: PublishParams[] = [];
    const client = {
      events: { publish: async (p: PublishParams) => void published.push(p) },
    } as unknown as AxonPush;
    const transport = (await createAxonPushWinstonTransport({
      client,
      channelId: "ch",
      mode: "sync",
    })) as {
      log(info: Record<string, unknown>, cb: () => void): void;
    };
    await inSpan(async (ids) => {
      await new Promise<void>((resolve) =>
        transport.log({ level: "info", message: "hi" }, resolve),
      );
      expect(published[0]).toMatchObject({ traceId: ids.traceId, spanId: ids.spanId });
    });
  });
});
