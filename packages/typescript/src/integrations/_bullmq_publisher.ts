import type { AxonPush } from "../client.js";
import { logger as sdkLogger } from "../logger.js";
import { captureContextEvent, withoutRequestContext } from "../request-context.js";
import { type PublishParams, pinEvent, publishEvent } from "../resources/events.js";
import {
  DEFAULT_FLUSH_TIMEOUT_MS,
  DEFAULT_QUEUE_SIZE,
  DEFAULT_SHUTDOWN_TIMEOUT_MS,
} from "./_publisher.js";

/**
 * Durable Redis-backed publisher using BullMQ.
 *
 * Each `submit()` enqueues a job to a BullMQ queue (a fast Redis LPUSH) —
 * jobs are executed by a separate worker process, so event publishing
 * survives app restarts and is retried on transient failures. Equivalent
 * of python-axonpush's `RqPublisher`.
 *
 * Tested against `bullmq@^5`. See https://docs.bullmq.io for connection
 * options. Requires `bun add bullmq` (optional peer dependency).
 */

type ConnectionLike = unknown;

export interface BullMQPublisherOptions {
  connection: ConnectionLike;
  queueName?: string;
  /** BullMQ job options — merged with the publisher defaults
   * (`attempts=3`, `removeOnComplete=true`, `removeOnFail` keeps 24h). */
  jobOptions?: Record<string, unknown>;
  /** Enqueues awaiting Redis before new events are dropped. Default: 1000. */
  queueSize?: number;
  /** Upper bound on `close()`. Default: 2000. */
  shutdownTimeoutMs?: number;
}

interface BullMQQueue {
  add(name: string, data: unknown, opts?: Record<string, unknown>): Promise<unknown>;
  close(): Promise<void>;
}

interface BullMQModule {
  Queue: new (name: string, opts: { connection: ConnectionLike }) => BullMQQueue;
  Worker: new (
    name: string,
    processor: (job: { data: unknown }) => Promise<void>,
    opts: { connection: ConnectionLike },
  ) => { close(): Promise<void> };
}

async function loadBullMQ(): Promise<BullMQModule> {
  try {
    const moduleName: string = "bullmq";
    return (await import(moduleName)) as unknown as BullMQModule;
  } catch {
    throw new Error(
      "BullMQPublisher requires the 'bullmq' optional peer dependency. " +
        "Install it with: bun add bullmq",
    );
  }
}

const DEFAULT_QUEUE_NAME = "axonpush";
const DEFAULT_JOB_OPTIONS: Record<string, unknown> = {
  attempts: 3,
  removeOnComplete: true,
  removeOnFail: { age: 86400 },
};

/**
 * Durable submit-ahead publisher. Mirrors {@link BackgroundPublisher}'s
 * surface (`submit`, `flush`, `close`, `Symbol.asyncDispose`) so callers
 * can swap implementations behind {@link PublisherHolder}.
 */
export class BullMQPublisher {
  private readonly queueName: string;
  private readonly jobOptions: Record<string, unknown>;
  private readonly connection: ConnectionLike;
  private queue: BullMQQueue | null = null;
  private initPromise: Promise<void> | null = null;
  private readonly queueSize: number;
  private readonly shutdownTimeoutMs: number;
  private inFlight = 0;
  private dropped = 0;
  private failed = 0;
  private closed = false;
  private abandoned = false;

  constructor(
    private readonly client: AxonPush,
    opts: BullMQPublisherOptions,
  ) {
    if (!opts.connection) {
      throw new Error("BullMQPublisher requires { connection } (IORedis instance or options).");
    }
    this.connection = opts.connection;
    this.queueName = opts.queueName ?? DEFAULT_QUEUE_NAME;
    this.queueSize = opts.queueSize ?? DEFAULT_QUEUE_SIZE;
    this.shutdownTimeoutMs = opts.shutdownTimeoutMs ?? DEFAULT_SHUTDOWN_TIMEOUT_MS;
    this.jobOptions = { ...DEFAULT_JOB_OPTIONS, ...(opts.jobOptions ?? {}) };
  }

  /** Events never handed to Redis: too many were waiting, or the publisher closed first. */
  get droppedCount(): number {
    return this.dropped;
  }

  /** Events Redis refused. */
  get failedCount(): number {
    return this.failed;
  }

  submit(params: PublishParams): void {
    params = captureContextEvent(this.client, params);
    if (this.closed || this.inFlight >= this.queueSize) {
      this.dropped++;
      return;
    }
    // BullMQ may run a job several times, so its identity must be in the job. A signal cannot be.
    const { signal: _signal, ...job } = pinEvent(this.client, params);
    this.inFlight++;
    void this.enqueue(job)
      .catch((err) => {
        if (this.abandoned) return;
        this.failed++;
        sdkLogger.warn(`axonpush bullmq enqueue failed: ${(err as Error).message ?? err}`);
      })
      .finally(() => {
        this.inFlight--;
      });
  }

  private async enqueue(params: PublishParams): Promise<void> {
    const queue = await this.ensureQueue();
    await queue.add("publish", params, this.jobOptions);
  }

  private async ensureQueue(): Promise<BullMQQueue> {
    if (this.queue) return this.queue;
    if (!this.initPromise) {
      this.initPromise = (async () => {
        const mod = await loadBullMQ();
        if (this.abandoned) return;
        this.queue = new mod.Queue(this.queueName, { connection: this.connection });
      })();
    }
    await this.initPromise;
    if (!this.queue) throw new Error("BullMQPublisher queue failed to initialize");
    return this.queue;
  }

  /**
   * Wait for in-flight enqueues to resolve. The Redis queue itself is
   * durable, so this only drains the local backlog.
   *
   * @returns False when enqueues were still pending at the deadline.
   */
  async flush(timeoutMs: number = DEFAULT_FLUSH_TIMEOUT_MS): Promise<boolean> {
    const deadline = Date.now() + timeoutMs;
    while (this.inFlight > 0) {
      if (Date.now() >= deadline) return false;
      await new Promise((r) => setTimeout(r, 1));
    }
    return true;
  }

  async close(timeoutMs: number = this.shutdownTimeoutMs): Promise<void> {
    if (this.closed) return;
    this.closed = true;
    const deadline = Date.now() + timeoutMs;
    await this.flush(timeoutMs);
    this.dropped += this.inFlight;
    this.abandoned = true;
    const queue = this.queue;
    this.queue = null;
    if (queue) {
      let timer: ReturnType<typeof setTimeout> | undefined;
      const expired = new Promise<void>((resolve) => {
        timer = setTimeout(resolve, Math.max(100, deadline - Date.now()));
      });
      await Promise.race([
        queue.close().catch((err) => {
          sdkLogger.warn(`axonpush bullmq queue close failed: ${(err as Error).message ?? err}`);
        }),
        expired,
      ]);
      clearTimeout(timer);
    }
    if (this.dropped > 0 || this.failed > 0)
      sdkLogger.warn(
        `axonpush bullmq publisher closed (${this.failed} events failed, ${this.dropped} dropped)`,
      );
  }

  async [Symbol.asyncDispose](): Promise<void> {
    await this.close();
  }
}

export interface BullMQWorkerOptions {
  client: AxonPush;
  connection: ConnectionLike;
  queueName?: string;
}

/**
 * Spin up a BullMQ worker that drains axonpush jobs and publishes them
 * via the provided client. Returns the worker instance — call
 * `.close()` on graceful shutdown.
 */
export async function createBullMQWorker(
  opts: BullMQWorkerOptions,
): Promise<{ close(): Promise<void> }> {
  const mod = await loadBullMQ();
  const queueName = opts.queueName ?? DEFAULT_QUEUE_NAME;
  const worker = new mod.Worker(
    queueName,
    async (job) => {
      // Failing closed is what makes BullMQ retry the job during an outage.
      await withoutRequestContext(() =>
        publishEvent(opts.client, job.data as PublishParams, { failOpen: false }),
      );
    },
    { connection: opts.connection },
  );
  return worker;
}
