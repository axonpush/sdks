import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { APIConnectionError, ValidationError } from "../../errors.js";
import { runInPublisherScope } from "../../integrations/_base.js";
import {
  BackgroundPublisher,
  detectServerless,
  type Flushable,
  flushAfterInvocation,
  inPublisherScope,
} from "../../integrations/_publisher.js";
import { logger } from "../../logger.js";
import type { PublishParams } from "../../resources/events.js";
import { getOrCreateTrace, withTrace } from "../../tracing.js";
import { makeFakeClient } from "../helpers/fake-client.js";

function makeParams(id: string, extra: Partial<PublishParams> = {}): PublishParams {
  return {
    identifier: id,
    payload: { body: id } as unknown as Record<string, never>,
    channelId: "ch-1",
    eventType: "app.log",
    ...extra,
  };
}

const ids = (events: { identifier?: unknown }[]) => events.map((event) => event.identifier);
const pause = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));
const hang = (_batch: unknown, _attempt: number, signal: AbortSignal) =>
  new Promise((_, reject) => {
    signal.addEventListener("abort", () => reject(signal.reason), { once: true });
  });

let warn: ReturnType<typeof vi.spyOn>;
beforeEach(() => {
  warn = vi.spyOn(logger, "warn").mockImplementation(() => {});
});
afterEach(() => {
  warn.mockRestore();
});

describe("BackgroundPublisher batching", () => {
  it("sends a burst through /events/batch, 50 per request, in order", async () => {
    const { client, published, batches } = makeFakeClient();
    const pub = new BackgroundPublisher(client);
    for (let i = 0; i < 120; i++) pub.submit(makeParams(`r_${i}`));
    expect(await pub.flush(2000)).toBe(true);
    expect(batches.map((batch) => batch.events.length)).toEqual([50, 50, 20]);
    expect(ids(published)).toEqual(Array.from({ length: 120 }, (_, i) => `r_${i}`));
    expect(new Set(batches.flatMap((b) => b.events.map((e) => e.dedupKey))).size).toBe(120);
    expect(batches[0]?.events[0]).toMatchObject({
      channel_id: "ch-1",
      eventType: "app.log",
      occurredAt: expect.any(String),
    });
    await pub.close();
    expect([pub.droppedCount, pub.failedCount]).toEqual([0, 0]);
    expect(warn).not.toHaveBeenCalled();
  });

  it("sends a partial batch after the flush interval without a flush call", async () => {
    const { client, batches } = makeFakeClient();
    const pub = new BackgroundPublisher(client, { flushIntervalMs: 20 });
    pub.submit(makeParams("a"));
    pub.submit(makeParams("b"));
    expect(batches).toHaveLength(0);
    await vi.waitFor(() => expect(batches).toHaveLength(1));
    expect(ids(batches[0]!.events)).toEqual(["a", "b"]);
    await pub.close();
  });

  it("leaves the time of records that carry their own to the server", async () => {
    const { client, batches } = makeFakeClient();
    const pub = new BackgroundPublisher(client);
    pub.submit(makeParams("timed", { payload: { timeUnixNano: "1" } as never }));
    await pub.flush();
    expect(batches[0]?.events[0]).not.toHaveProperty("occurredAt");
    await pub.close();
  });

  it("binds the trace of the caller, not of the drain loop", async () => {
    const { client, batches } = makeFakeClient();
    client.getOrCreateTrace = (seed?: string) => getOrCreateTrace(seed);
    const pub = new BackgroundPublisher(client);
    withTrace("a".repeat(32), () => pub.submit(makeParams("one")));
    withTrace("b".repeat(32), () => pub.submit(makeParams("two")));
    await pub.flush();
    expect(batches[0]?.events.map((event) => event.traceId)).toEqual([
      "a".repeat(32),
      "b".repeat(32),
    ]);
    await pub.close();
  });

  it("splits by environment and by size", async () => {
    const { client, batches } = makeFakeClient();
    const pub = new BackgroundPublisher(client);
    pub.submit(makeParams("p1", { environment: "production" }));
    pub.submit(makeParams("p2", { environment: "production" }));
    pub.submit(makeParams("s1", { environment: "staging" }));
    await pub.flush();
    expect(batches.map((b) => [b.environment, b.events.length])).toEqual([
      ["production", 2],
      ["staging", 1],
    ]);

    batches.length = 0;
    const payload = { body: "x".repeat(300 * 1024) } as never;
    for (let i = 0; i < 5; i++) pub.submit(makeParams(`big_${i}`, { payload }));
    await pub.flush();
    expect(batches.map((b) => b.events.length)).toEqual([3, 2]);
    for (const batch of batches) expect(batch.bytes).toBeLessThan(1024 * 1024);
    await pub.close();
  });

  it("retries only the events the server marks retryable", async () => {
    const { client, batches } = makeFakeClient((batch, attempt) => ({
      results: batch.events.map((_, index) => ({
        index,
        status: attempt > 1 || index === 0 ? "accepted" : index === 1 ? "retryable" : "rejected",
        ...(index === 2 ? { errorCode: "channel_not_found" } : {}),
      })),
    }));
    const pub = new BackgroundPublisher(client);
    for (const id of ["ok", "again", "bad"]) pub.submit(makeParams(id));
    await pub.flush();
    expect(batches.map((b) => ids(b.events))).toEqual([["ok", "again", "bad"], ["again"]]);
    expect(batches[1]?.events[0]?.dedupKey).toBe(batches[0]?.events[1]?.dedupKey);
    expect(pub.failedCount).toBe(1);
    expect(warn.mock.calls[0]?.[0]).toContain("channel_not_found");
    await pub.close();
  });

  it("isolates the event that makes the server refuse the whole batch", async () => {
    const accepted: unknown[] = [];
    const { client } = makeFakeClient((batch) => {
      if (ids(batch.events).includes("bad")) throw new ValidationError("bad event");
      accepted.push(...ids(batch.events));
      return { results: [] };
    });
    const pub = new BackgroundPublisher(client);
    for (const id of ["a", "b", "bad", "c", "d"]) pub.submit(makeParams(id));
    await pub.flush();
    expect(accepted).toEqual(["a", "b", "c", "d"]);
    expect(pub.failedCount).toBe(1);
    await pub.close();
  });

  it("skips an event whose own signal aborted, and only that one", async () => {
    const { client, batches } = makeFakeClient();
    const controller = new AbortController();
    const pub = new BackgroundPublisher(client);
    pub.submit(makeParams("cancelled", { signal: controller.signal }));
    pub.submit(makeParams("kept"));
    controller.abort();
    await pub.flush();
    expect(ids(batches[0]!.events)).toEqual(["kept"]);
    expect(pub.failedCount).toBe(1);
    await pub.close();
  });

  it("counts an event that cannot be serialized and delivers the rest", async () => {
    const { client, batches } = makeFakeClient();
    const pub = new BackgroundPublisher(client);
    pub.submit(makeParams("bigint", { payload: { n: 1n } as never }));
    pub.submit(makeParams("fine"));
    await pub.flush();
    expect(ids(batches[0]!.events)).toEqual(["fine"]);
    expect(pub.failedCount).toBe(1);
    await pub.close();
  });
});

describe("BackgroundPublisher losses and shutdown", () => {
  it("counts an outage and reports it once per interval", async () => {
    const { client } = makeFakeClient(() => {
      throw new APIConnectionError("connect ECONNREFUSED");
    });
    const pub = new BackgroundPublisher(client);
    for (let i = 0; i < 120; i++) pub.submit(makeParams(`r_${i}`));
    await pub.flush();
    expect([pub.droppedCount, pub.failedCount]).toEqual([0, 120]);
    expect(warn).toHaveBeenCalledTimes(1);
    expect(warn.mock.calls[0]?.[0]).toContain("connect ECONNREFUSED");
    await pub.close();
    expect(warn.mock.calls[1]?.[0]).toContain("120 events failed, 0 dropped");
  });

  it("keeps draining after a failure", async () => {
    let down = true;
    const { client, published } = makeFakeClient(() => {
      if (down) throw new APIConnectionError("down");
      return { results: [] };
    });
    const pub = new BackgroundPublisher(client);
    pub.submit(makeParams("will_fail"));
    await pub.flush();
    down = false;
    pub.submit(makeParams("should_succeed"));
    await pub.flush();
    expect(ids(published)).toEqual(["should_succeed"]);
    await pub.close();
  });

  it("runs inside the publisher scope", async () => {
    let scoped: boolean | undefined;
    const { client } = makeFakeClient(() => {
      scoped = inPublisherScope();
      return { results: [] };
    });
    const pub = new BackgroundPublisher(client);
    pub.submit(makeParams("scoped"));
    await pub.flush();
    expect(scoped).toBe(true);
    expect(inPublisherScope()).toBe(false);
    await pub.close();
  });

  it("flush returns false at its deadline and keeps the events", async () => {
    const { client, published } = makeFakeClient(() => pause(150));
    const pub = new BackgroundPublisher(client);
    for (let i = 0; i < 10; i++) pub.submit(makeParams(`x_${i}`));
    const start = performance.now();
    expect(await pub.flush(20)).toBe(false);
    expect(performance.now() - start).toBeLessThan(120);
    await pub.close();
    expect(published).toHaveLength(10);
    expect(pub.droppedCount).toBe(0);
  });

  it("close drains pending records", async () => {
    const { client, published } = makeFakeClient();
    const pub = new BackgroundPublisher(client);
    for (let i = 0; i < 5; i++) pub.submit(makeParams(`r_${i}`));
    await pub.close();
    expect(published).toHaveLength(5);
  });

  it("close is bounded by a server that never answers, and counts what it abandons", async () => {
    let signal: AbortSignal | undefined;
    const { client } = makeFakeClient((batch, attempt, s) => {
      signal = s;
      return hang(batch, attempt, s);
    });
    const pub = new BackgroundPublisher(client, { shutdownTimeoutMs: 50 });
    for (let i = 0; i < 70; i++) pub.submit(makeParams(`x_${i}`));
    const start = performance.now();
    await pub.close();
    expect(performance.now() - start).toBeLessThan(1000);
    expect(signal?.aborted).toBe(true);
    await pause(10);
    expect([pub.droppedCount, pub.failedCount]).toEqual([70, 0]);
    pub.submit(makeParams("late"));
    expect(pub.droppedCount).toBe(71);
  });

  it("close is idempotent", async () => {
    const { client } = makeFakeClient();
    const pub = new BackgroundPublisher(client);
    await pub.close();
    await pub.close();
  });
});

describe("BackgroundPublisher overflow policies", () => {
  it("'drop-oldest' evicts the head", async () => {
    const { client, published } = makeFakeClient(() => pause(20));
    const pub = new BackgroundPublisher(client, { queueSize: 2 });
    for (let i = 0; i < 10; i++) pub.submit(makeParams(`x_${i}`));
    await pub.flush();
    expect(pub.droppedCount).toBe(6);
    expect(ids(published)).toEqual(["x_0", "x_1", "x_8", "x_9"]);
    await pub.close();
  });

  it.each(["drop-newest", "block"] as const)("'%s' refuses new submissions", async (policy) => {
    const { client, published } = makeFakeClient(() => pause(20));
    const pub = new BackgroundPublisher(client, { queueSize: 2, overflowPolicy: policy });
    for (let i = 0; i < 10; i++) pub.submit(makeParams(`x_${i}`));
    await pub.flush();
    expect(pub.droppedCount).toBe(6);
    expect(ids(published)).toEqual(["x_0", "x_1", "x_2", "x_3"]);
    await pub.close();
  });
});

describe("runInPublisherScope helper", () => {
  it("sets the flag for the synchronous body", () => {
    expect(inPublisherScope()).toBe(false);
    runInPublisherScope(() => {
      expect(inPublisherScope()).toBe(true);
    });
    expect(inPublisherScope()).toBe(false);
  });
});

describe("detectServerless", () => {
  const VARS = [
    "AWS_LAMBDA_FUNCTION_NAME",
    "FUNCTION_TARGET",
    "AZURE_FUNCTIONS_ENVIRONMENT",
  ] as const;

  const saved: Record<string, string | undefined> = {};

  beforeEach(() => {
    for (const v of VARS) {
      saved[v] = process.env[v];
      delete process.env[v];
    }
  });

  afterEach(() => {
    for (const v of VARS) {
      if (saved[v] !== undefined) process.env[v] = saved[v];
      else delete process.env[v];
    }
  });

  it("returns null when no marker env var is set", () => {
    expect(detectServerless()).toBeNull();
  });

  it("detects AWS Lambda", () => {
    process.env.AWS_LAMBDA_FUNCTION_NAME = "my-function";
    expect(detectServerless()).toBe("AWS Lambda");
  });

  it("detects Google Cloud Functions", () => {
    process.env.FUNCTION_TARGET = "handler";
    expect(detectServerless()).toBe("Google Cloud Functions");
  });

  it("detects Azure Functions", () => {
    process.env.AZURE_FUNCTIONS_ENVIRONMENT = "Development";
    expect(detectServerless()).toBe("Azure Functions");
  });
});

describe("flushAfterInvocation", () => {
  class FakeHandler implements Flushable {
    public flushes = 0;
    public lastTimeout: number | undefined;
    async flush(timeoutMs?: number): Promise<void> {
      this.flushes++;
      this.lastTimeout = timeoutMs;
    }
  }

  it("wraps and flushes on success", async () => {
    const h = new FakeHandler();
    const wrapped = flushAfterInvocation(h, async (x: number) => x * 2);
    expect(await wrapped(3)).toBe(6);
    expect(h.flushes).toBe(1);
  });

  it("flushes even when the wrapped function throws", async () => {
    const h = new FakeHandler();
    const wrapped = flushAfterInvocation(h, async () => {
      throw new Error("boom");
    });
    await expect(wrapped()).rejects.toThrow("boom");
    expect(h.flushes).toBe(1);
  });

  it("supports multiple handlers", async () => {
    const h1 = new FakeHandler();
    const h2 = new FakeHandler();
    const wrapped = flushAfterInvocation([h1, h2], async () => "ok");
    expect(await wrapped()).toBe("ok");
    expect(h1.flushes).toBe(1);
    expect(h2.flushes).toBe(1);
  });

  it("forwards the custom timeout", async () => {
    const h = new FakeHandler();
    const wrapped = flushAfterInvocation(h, async () => "ok", { timeoutMs: 1500 });
    await wrapped();
    expect(h.lastTimeout).toBe(1500);
  });

  it("default timeout is 5 seconds", async () => {
    const h = new FakeHandler();
    const wrapped = flushAfterInvocation(h, async () => "ok");
    await wrapped();
    expect(h.lastTimeout).toBe(5000);
  });

  it("handler flush errors are swallowed", async () => {
    const warnSpy = vi.fn();
    const h: Flushable = {
      async flush() {
        throw new Error("flush exploded");
      },
    };
    const sdkLogger = await import("../../logger.js");
    const origWarn = sdkLogger.logger.warn.bind(sdkLogger.logger);
    sdkLogger.logger.warn = ((...args: unknown[]) => {
      warnSpy(...args);
      return origWarn(...(args as Parameters<typeof origWarn>));
    }) as typeof sdkLogger.logger.warn;

    try {
      const wrapped = flushAfterInvocation(h, async () => "ok");
      expect(await wrapped()).toBe("ok");
      expect(warnSpy).toHaveBeenCalled();
    } finally {
      sdkLogger.logger.warn = origWarn;
    }
  });
});
