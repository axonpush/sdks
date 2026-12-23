import { AsyncLocalStorage } from "node:async_hooks";
import PQueue from "p-queue";
import type { AxonPush } from "../client.js";
import { logger as sdkLogger } from "../logger.js";
import { captureContextEvent, withoutRequestContext } from "../request-context.js";
import { buildEventBody, type PublishParams } from "../resources/events.js";
import { MAX_BATCH_EVENTS, type PreparedEvent, sendEvents } from "./_batch.js";

const publisherScope = new AsyncLocalStorage<true>();

/**
 * Run `fn` inside a marker scope identifying that the current async
 * flow is traversing the publisher's emit path. Logging integrations
 * check this flag (via {@link inPublisherScope}) and skip their own
 * emission so internal SDK warnings can never loop back through a
 * patched logger.
 */
export function runInPublisherScope<T>(fn: () => T): T {
  return publisherScope.run(true, fn);
}

/** True when the current async flow is inside a publisher emit path. */
export function inPublisherScope(): boolean {
  return publisherScope.getStore() === true;
}

/**
 * Shared non-blocking publisher used by the logging integrations
 * (pino, winston, console capture, OpenTelemetry span exporter).
 *
 * `submit()` never touches the network on the caller's path: it binds the
 * event to the caller's trace, pushes it onto a bounded in-memory queue and
 * returns. A background drain loop sends up to 50 events per request to
 * `POST /events/batch`, waiting at most `flushIntervalMs` for a batch to fill.
 *
 * Losses are counted: {@link BackgroundPublisher.droppedCount} for events that
 * were never sent, {@link BackgroundPublisher.failedCount} for events axonpush
 * refused or could not be reached for. Both are reported through the SDK
 * logger at most once per `dropWarningIntervalMs`.
 *
 * The drain path is wrapped with `runInPublisherScope` so that any
 * downstream `console.warn` / `logger.warn` produced while publishing
 * cannot loop back into a logging integration that has patched the
 * caller's logger.
 *
 * Call `flush(timeoutMs?)` at known checkpoints (end of a Lambda
 * invocation, end of a test) to guarantee delivery. `close()` drains
 * pending records and stops the drain loop; an atexit-style
 * `beforeExit` / `SIGTERM` / `SIGINT` hook closes all live publishers
 * automatically on normal process shutdown.
 */

export const DEFAULT_QUEUE_SIZE = 1000;
export const DEFAULT_SHUTDOWN_TIMEOUT_MS = 2000;
export const DEFAULT_FLUSH_TIMEOUT_MS = 5000;
export const DEFAULT_FLUSH_INTERVAL_MS = 200;
export const DEFAULT_DROP_WARNING_INTERVAL_MS = 10_000;
export const DEFAULT_CONCURRENCY = 1;

const IDLE_POLL_INTERVAL_MS = 5;

export type PublisherMode = "background" | "sync" | "bullmq";

/**
 * What the publisher does when its bounded queue is full.
 *
 * - `drop-oldest` (default): evict the head entry to make room — newest
 *   submissions always make it in.
 * - `drop-newest`: silently drop the incoming submission — oldest
 *   entries are preserved.
 * - `block`: deprecated for synchronous submit; drops newest when full.
 *   Use submitAsync for bounded, awaitable admission instead.
 */
export type OverflowPolicy = "drop-oldest" | "drop-newest" | "block";

export interface BackgroundPublisherOptions {
  queueSize?: number;
  /** Default: `'drop-oldest'`. */
  overflowPolicy?: OverflowPolicy;
  shutdownTimeoutMs?: number;
  dropWarningIntervalMs?: number;
  /** Batches in flight at once. Default: 1. */
  concurrency?: number;
  /** How long an event may wait for others to share its request. Default: 200. */
  flushIntervalMs?: number;
}

export class BackgroundPublisher {
  private readonly client: AxonPush;
  private readonly queueSize: number;
  private readonly overflowPolicy: OverflowPolicy;
  private readonly shutdownTimeoutMs: number;
  private readonly dropWarningIntervalMs: number;
  private readonly concurrency: number;
  private readonly flushIntervalMs: number;
  private readonly queue: PreparedEvent[] = [];
  private readonly executor: PQueue;
  private readonly stop = new AbortController();
  private readonly waiters: {
    event: PreparedEvent;
    resolve: (accepted: boolean) => void;
    reject: (error: unknown) => void;
    signal?: AbortSignal;
    abort?: () => void;
  }[] = [];
  private inFlight = 0;
  private flushing = 0;
  private linger: ReturnType<typeof setTimeout> | undefined;
  private drops = 0;
  private failures = 0;
  private lastLossWarn = Number.NEGATIVE_INFINITY;
  private closed = false;

  constructor(client: AxonPush, opts: BackgroundPublisherOptions = {}) {
    this.client = client;
    this.queueSize = opts.queueSize ?? DEFAULT_QUEUE_SIZE;
    this.overflowPolicy = opts.overflowPolicy ?? "drop-oldest";
    this.shutdownTimeoutMs = opts.shutdownTimeoutMs ?? DEFAULT_SHUTDOWN_TIMEOUT_MS;
    this.dropWarningIntervalMs = opts.dropWarningIntervalMs ?? DEFAULT_DROP_WARNING_INTERVAL_MS;
    this.concurrency = Math.max(1, opts.concurrency ?? DEFAULT_CONCURRENCY);
    if (
      !Number.isInteger(this.queueSize) ||
      this.queueSize < 1 ||
      !Number.isInteger(this.concurrency)
    )
      throw new RangeError("Publisher capacity and concurrency must be positive integers");
    this.flushIntervalMs = opts.flushIntervalMs ?? DEFAULT_FLUSH_INTERVAL_MS;
    this.executor = new PQueue({ concurrency: this.concurrency });
    registerPublisher(this);
  }

  /** Events never sent: the queue was full, or the publisher closed first. */
  get droppedCount(): number {
    return this.drops;
  }

  /** Events lost because axonpush refused them or could not be reached. */
  get failedCount(): number {
    return this.failures;
  }

  submit(params: PublishParams): void {
    if (this.closed) {
      this.recordDrop();
      return;
    }
    const event = this.prepare(params);
    if (!event) return;
    if (this.queue.length >= this.queueSize) {
      this.handleOverflow(event);
      return;
    }
    this.queue.push(event);
    this.ensureDraining();
  }

  /** Await bounded admission. False means closed or admission waiters are full. */
  async submitAsync(params: PublishParams, opts: { signal?: AbortSignal } = {}): Promise<boolean> {
    opts.signal?.throwIfAborted();
    if (this.closed) {
      this.recordDrop();
      return false;
    }
    const event = this.prepare(params);
    if (!event) return false;
    if (this.queue.length < this.queueSize) {
      this.queue.push(event);
      this.ensureDraining();
      return true;
    }
    if (this.waiters.length >= this.queueSize) {
      this.recordDrop();
      return false;
    }
    return new Promise<boolean>((resolve, reject) => {
      const waiter = {
        event,
        resolve,
        reject,
        signal: opts.signal,
        abort: undefined as (() => void) | undefined,
      };
      waiter.abort = () => {
        const i = this.waiters.indexOf(waiter);
        if (i >= 0) this.waiters.splice(i, 1);
        reject(opts.signal?.reason);
      };
      opts.signal?.addEventListener("abort", waiter.abort, { once: true });
      this.waiters.push(waiter);
    });
  }

  private prepare(params: PublishParams): PreparedEvent | undefined {
    const bound = captureContextEvent(this.client, params);
    try {
      const body = buildEventBody(this.client, bound);
      const sourceTime = bound.payload.startTimeUnixNano ?? bound.payload.timeUnixNano;
      if (!body.occurredAt && sourceTime === undefined) body.occurredAt = new Date().toISOString();
      return { body, environment: bound.environment, signal: bound.signal };
    } catch (error) {
      this.recordFailures(1, error);
      return undefined;
    }
  }

  private admitWaiters(): void {
    while (this.waiters.length && this.queue.length < this.queueSize) {
      const waiter = this.waiters.shift();
      if (!waiter) break;
      if (waiter.abort) waiter.signal?.removeEventListener("abort", waiter.abort);
      this.queue.push(waiter.event);
      waiter.resolve(true);
    }
  }

  /**
   * Send what is queued without waiting for batches to fill.
   *
   * @param timeoutMs Upper bound on the wait. Default: 5000.
   * @returns False when events were still pending at the deadline; they stay queued.
   */
  async flush(timeoutMs: number = DEFAULT_FLUSH_TIMEOUT_MS): Promise<boolean> {
    const deadline = Date.now() + timeoutMs;
    this.flushing++;
    try {
      while (this.queue.length > 0 || this.inFlight > 0 || this.waiters.length > 0) {
        this.ensureDraining();
        if (Date.now() >= deadline) return false;
        await sleep(IDLE_POLL_INTERVAL_MS);
      }
      return true;
    } finally {
      this.flushing--;
    }
  }

  /** Flush within the shutdown timeout, then abandon and count what is left. */
  async close(timeoutMs?: number): Promise<void> {
    if (this.closed) {
      unregisterPublisher(this);
      return;
    }
    this.closed = true;
    await this.flush(timeoutMs ?? this.shutdownTimeoutMs);
    clearTimeout(this.linger);
    const abandoned = this.inFlight + this.queue.length + this.waiters.length;
    this.stop.abort(new DOMException("Publisher closed", "AbortError"));
    this.queue.length = 0;
    for (const waiter of this.waiters.splice(0)) {
      if (waiter.abort) waiter.signal?.removeEventListener("abort", waiter.abort);
      waiter.resolve(false);
    }
    this.drops += abandoned;
    if (this.drops > 0 || this.failures > 0) this.warnLosses("publisher closed");
    unregisterPublisher(this);
  }

  async [Symbol.asyncDispose](): Promise<void> {
    await this.close();
  }

  private handleOverflow(event: PreparedEvent): void {
    if (this.overflowPolicy === "drop-oldest") {
      this.queue.shift();
      this.queue.push(event);
      this.ensureDraining();
    }
    this.recordDrop();
  }

  private ensureDraining(): void {
    const full = Math.min(MAX_BATCH_EVENTS, this.queueSize);
    while (this.executor.pending < this.concurrency && this.queue.length > 0) {
      if (this.queue.length < full && this.flushing === 0) {
        this.linger ??= setTimeout(() => {
          this.linger = undefined;
          this.drainBatch();
        }, this.flushIntervalMs);
        return;
      }
      this.drainBatch();
    }
  }

  private drainBatch(): void {
    clearTimeout(this.linger);
    this.linger = undefined;
    if (this.executor.pending >= this.concurrency) return;
    const batch = this.queue.splice(0, MAX_BATCH_EVENTS);
    if (batch.length === 0) return;
    this.inFlight += batch.length;
    this.admitWaiters();
    void this.executor
      .add(async () => {
        const { lost, error } = await runInPublisherScope(() =>
          withoutRequestContext(() => sendEvents(this.client, batch, this.stop.signal)),
        ).catch((error: unknown) => ({ lost: batch.length, error }));
        if (lost > 0 && !this.stop.signal.aborted) this.recordFailures(lost, error);
      })
      .finally(() => {
        this.inFlight -= batch.length;
        if (!this.stop.signal.aborted) this.ensureDraining();
      });
  }

  private recordDrop(): void {
    this.drops++;
    this.warnLosses(
      this.closed ? "publisher is closed" : "publisher queue full; consider a larger queueSize",
      true,
    );
  }

  private recordFailures(count: number, error: unknown): void {
    this.failures += count;
    this.warnLosses(`publish failed: ${(error as Error)?.message ?? error}`, true);
  }

  private warnLosses(reason: string, rateLimited = false): void {
    const now = performance.now();
    if (rateLimited && now - this.lastLossWarn < this.dropWarningIntervalMs) return;
    this.lastLossWarn = now;
    runInPublisherScope(() =>
      sdkLogger.warn(
        `axonpush ${reason} (${this.failures} events failed, ${this.drops} dropped so far)`,
      ),
    );
  }
}

const SERVERLESS_MARKERS: ReadonlyArray<readonly [string, string]> = [
  ["AWS_LAMBDA_FUNCTION_NAME", "AWS Lambda"],
  ["FUNCTION_TARGET", "Google Cloud Functions"],
  ["AZURE_FUNCTIONS_ENVIRONMENT", "Azure Functions"],
] as const;

export function detectServerless(): string | null {
  for (const [envVar, name] of SERVERLESS_MARKERS) {
    if (process.env[envVar]) return name;
  }
  return null;
}

export interface Flushable {
  // Return value is ignored by `flushAfterInvocation`; widened to `unknown`
  // so both the background publisher (`Promise<void>`) and the telemetry
  // handle (`Promise<boolean>`) satisfy it.
  flush(timeoutMs?: number): Promise<unknown>;
}

export function flushAfterInvocation<TArgs extends unknown[], TReturn>(
  handlers: Flushable | readonly Flushable[],
  fn: (...args: TArgs) => Promise<TReturn> | TReturn,
  opts: { timeoutMs?: number } = {},
): (...args: TArgs) => Promise<TReturn> {
  const list = Array.isArray(handlers) ? handlers : [handlers as Flushable];
  const timeoutMs = opts.timeoutMs ?? 5000;
  return async (...args: TArgs): Promise<TReturn> => {
    try {
      return await fn(...args);
    } finally {
      for (const h of list) {
        try {
          await h.flush(timeoutMs);
        } catch (err) {
          sdkLogger.warn(`flushAfterInvocation: ${(err as Error).message ?? err}`);
        }
      }
    }
  };
}

const LIVE_PUBLISHERS = new Set<BackgroundPublisher>();
let lifecycleInstalled = false;

function registerPublisher(p: BackgroundPublisher): void {
  LIVE_PUBLISHERS.add(p);
  installLifecycleHooks();
}

function unregisterPublisher(p: BackgroundPublisher): void {
  LIVE_PUBLISHERS.delete(p);
}

function installLifecycleHooks(): void {
  if (lifecycleInstalled) return;
  if (typeof process === "undefined" || typeof process.on !== "function") return;
  lifecycleInstalled = true;

  const drainAll = async (): Promise<void> => {
    const all = Array.from(LIVE_PUBLISHERS);
    await Promise.all(
      all.map((p) =>
        p.close().catch((err) => {
          sdkLogger.warn(`axonpush publisher close failed: ${(err as Error).message ?? err}`);
        }),
      ),
    );
  };

  process.on("beforeExit", () => {
    void drainAll();
  });

  const signalHandler = (signal: NodeJS.Signals) => {
    void drainAll().finally(() => {
      process.kill(process.pid, signal);
    });
    process.removeListener(signal, signalHandler);
  };

  process.once("SIGTERM", signalHandler);
  process.once("SIGINT", signalHandler);
}

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}
