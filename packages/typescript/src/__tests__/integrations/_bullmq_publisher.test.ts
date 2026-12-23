import { describe, expect, it, vi } from "vitest";
import { AxonPush } from "../../client.js";
import { APIConnectionError } from "../../errors.js";
import { BullMQPublisher, createBullMQWorker } from "../../integrations/_bullmq_publisher.js";
import * as bullmqEntry from "../../integrations/bullmq.js";
import { logger } from "../../logger.js";
import { type PublishParams, publishEvent } from "../../resources/events.js";
import { withTrace } from "../../tracing.js";

function makeParams(id: string): PublishParams {
  return {
    identifier: id,
    payload: { body: id } as unknown as Record<string, never>,
    channelId: "ch-1",
    eventType: "app.log",
  };
}

const fakeClient = new AxonPush({ apiKey: "k", tenantId: "t", baseUrl: "http://127.0.0.1:1" });

class FakeQueue {
  public added: Array<{ name: string; data: unknown; opts?: unknown }> = [];
  public closed = false;
  async add(name: string, data: unknown, opts?: unknown): Promise<void> {
    this.added.push({ name, data, opts });
  }
  async close(): Promise<void> {
    this.closed = true;
  }
}

async function flushMicrotasks(): Promise<void> {
  for (let i = 0; i < 5; i++) await Promise.resolve();
  await new Promise((r) => setTimeout(r, 0));
}

describe("BullMQPublisher", () => {
  it("throws if constructed without a connection", () => {
    expect(
      () => new BullMQPublisher(fakeClient, { connection: undefined as unknown as object }),
    ).toThrow(/connection/);
  });

  it("surfaces a helpful error when bullmq isn't installed", async () => {
    const publisher = new BullMQPublisher(fakeClient, { connection: {} });
    try {
      await (publisher as unknown as { ensureQueue(): Promise<unknown> }).ensureQueue();
    } catch (err) {
      expect((err as Error).message).toMatch(/bullmq/);
    }
    await publisher.close();
  });

  it("enqueues jobs when a queue is wired", async () => {
    const fakeQueue = new FakeQueue();
    const publisher = new BullMQPublisher(fakeClient, { connection: {} });
    (publisher as unknown as { queue: FakeQueue }).queue = fakeQueue;

    publisher.submit(makeParams("e1"));
    publisher.submit(makeParams("e2"));
    await flushMicrotasks();

    expect(fakeQueue.added).toHaveLength(2);
    expect(fakeQueue.added[0]?.name).toBe("publish");
    expect((fakeQueue.added[0]?.data as PublishParams).identifier).toBe("e1");
    expect(fakeQueue.added[0]?.opts).toMatchObject({ attempts: 3 });

    await publisher.close();
    expect(fakeQueue.closed).toBe(true);
  });

  it("flush waits for in-flight enqueues", async () => {
    const fakeQueue = new FakeQueue();
    const publisher = new BullMQPublisher(fakeClient, { connection: {} });
    (publisher as unknown as { queue: FakeQueue }).queue = fakeQueue;

    publisher.submit(makeParams("e1"));
    await publisher.flush(2000);

    expect(fakeQueue.added).toHaveLength(1);
    await publisher.close();
  });

  it("drops submissions after close and counts them", async () => {
    const fakeQueue = new FakeQueue();
    const publisher = new BullMQPublisher(fakeClient, { connection: {} });
    (publisher as unknown as { queue: FakeQueue }).queue = fakeQueue;

    await publisher.close();
    publisher.submit(makeParams("e1"));
    publisher.submit(makeParams("e2"));
    await flushMicrotasks();

    expect(fakeQueue.added).toHaveLength(0);
    expect(publisher.droppedCount).toBe(2);
  });

  it("close honours a timeout when nothing is in-flight", async () => {
    const publisher = new BullMQPublisher(fakeClient, { connection: {} });
    await expect(publisher.close(50)).resolves.toBeUndefined();
  });

  it("merges user jobOptions over defaults", async () => {
    const fakeQueue = new FakeQueue();
    const publisher = new BullMQPublisher(fakeClient, {
      connection: {},
      jobOptions: { attempts: 7 },
    });
    (publisher as unknown as { queue: FakeQueue }).queue = fakeQueue;

    publisher.submit(makeParams("e1"));
    await flushMicrotasks();

    expect(fakeQueue.added[0]?.opts).toMatchObject({
      attempts: 7,
      removeOnComplete: true,
    });

    await publisher.close();
  });

  it("bounds the wait for a Redis that never answers and counts the losses", async () => {
    const warn = vi.spyOn(logger, "warn").mockImplementation(() => {});
    const never = () => new Promise<void>(() => {});
    const publisher = new BullMQPublisher(fakeClient, {
      connection: {},
      queueSize: 2,
      shutdownTimeoutMs: 30,
    });
    (publisher as unknown as { queue: unknown }).queue = { add: never, close: never };

    for (const id of ["e1", "e2", "e3"]) publisher.submit(makeParams(id));
    expect(publisher.droppedCount).toBe(1);
    expect(await publisher.flush(10)).toBe(false);
    const start = performance.now();
    await publisher.close();
    expect(performance.now() - start).toBeLessThan(1000);
    expect([publisher.droppedCount, publisher.failedCount]).toEqual([3, 0]);
    expect(warn.mock.calls.at(-1)?.[0]).toContain("3 dropped");
    warn.mockRestore();
  });

  it("counts enqueues Redis refuses", async () => {
    const warn = vi.spyOn(logger, "warn").mockImplementation(() => {});
    const publisher = new BullMQPublisher(fakeClient, { connection: {} });
    (publisher as unknown as { queue: unknown }).queue = {
      add: () => Promise.reject(new Error("READONLY")),
      close: async () => {},
    };
    publisher.submit(makeParams("e1"));
    await publisher.flush();
    expect(publisher.failedCount).toBe(1);
    await publisher.close();
    warn.mockRestore();
  });
});

describe("publishEvent in a worker", () => {
  it("fails closed so the job is retried, even on a fail-open client", async () => {
    const client = new AxonPush({
      apiKey: "k",
      tenantId: "t",
      baseUrl: "http://127.0.0.1:1",
      failOpen: true,
      maxRetries: 0,
    });
    await expect(
      publishEvent(client, makeParams("job"), { failOpen: false }),
    ).rejects.toBeInstanceOf(APIConnectionError);
  });
});

describe("a job BullMQ runs more than once", () => {
  type Processor = (job: { data: unknown }) => Promise<void>;

  async function queued(params: PublishParams, submit = (run: () => void) => run()) {
    const queue = new FakeQueue();
    const publisher = new BullMQPublisher(fakeClient, { connection: {} });
    (publisher as unknown as { queue: FakeQueue }).queue = queue;
    submit(() => publisher.submit(params));
    await publisher.close();
    return JSON.parse(JSON.stringify(queue.added[0]?.data)) as PublishParams;
  }

  async function runTwice(data: PublishParams): Promise<Record<string, unknown>[]> {
    let run: Processor | undefined;
    vi.doMock("bullmq", () => ({
      Queue: FakeQueue,
      Worker: class {
        constructor(_name: string, processor: Processor) {
          run = processor;
        }
        async close(): Promise<void> {}
      },
    }));
    const bodies: Record<string, unknown>[] = [];
    vi.stubGlobal("fetch", async (input: RequestInfo | URL, init?: RequestInit) => {
      bodies.push((await new Request(input, init).json()) as Record<string, unknown>);
      throw new TypeError("connection reset");
    });
    try {
      const client = new AxonPush({
        apiKey: "k",
        tenantId: "t",
        baseUrl: "http://127.0.0.1:1",
        maxRetries: 0,
      });
      await createBullMQWorker({ client, connection: {} });
      for (let attempt = 0; attempt < 2; attempt++)
        await expect(run?.({ data })).rejects.toBeInstanceOf(APIConnectionError);
    } finally {
      vi.unstubAllGlobals();
      vi.doUnmock("bullmq");
    }
    return bodies;
  }

  it("sends the same event each time, dated when it was submitted", async () => {
    const before = Date.now();
    const data = await queued({ ...makeParams("e1"), signal: new AbortController().signal });
    const after = Date.now();
    await new Promise((r) => setTimeout(r, 5));
    const [first, second] = await runTwice(data);

    expect(first?.dedupKey).toMatch(/^[0-9a-f-]{36}$/);
    expect(first?.traceId).toMatch(/^[0-9a-f]{32}$/);
    expect(first?.spanId).toMatch(/^[0-9a-f]{16}$/);
    const occurredAt = Date.parse(first?.occurredAt as string);
    expect(occurredAt).toBeGreaterThanOrEqual(before);
    expect(occurredAt).toBeLessThanOrEqual(after);
    expect(second).toEqual(first);
  });

  it("keeps the caller's ids, trace and source time", async () => {
    const traceId = "a".repeat(32);
    const params = { ...makeParams("e1"), dedupKey: "mine", payload: { timeUnixNano: "1" } };
    const [first, second] = await runTwice(await queued(params, (run) => withTrace(traceId, run)));
    expect(first).toMatchObject({ dedupKey: "mine", traceId });
    expect(first).not.toHaveProperty("occurredAt");
    expect(second).toEqual(first);
  });
});

describe("integrations/bullmq sub-path", () => {
  it("re-exports the BullMQ publisher and worker factory", () => {
    expect(bullmqEntry.BullMQPublisher).toBe(BullMQPublisher);
    expect(typeof bullmqEntry.createBullMQWorker).toBe("function");
  });
});
