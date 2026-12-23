import { setTimeout as delay } from "node:timers/promises";
import { createEventBatch } from "../_internal/api/sdk.gen.js";
import type { EventBody } from "../_internal/api/types.gen.js";
import { RETRY_BACKOFF_MS } from "../_internal/transport.js";
import type { AxonPush } from "../client.js";
import { AxonPushError } from "../errors.js";

/** Limits of `POST /events/batch`; the byte limit leaves room under 1 MiB for the envelope. */
export const MAX_BATCH_EVENTS = 50;
export const MAX_BATCH_BYTES = 1000 * 1024;

export interface PreparedEvent {
  body: EventBody;
  environment?: string;
  signal?: AbortSignal;
}

export interface BatchLoss {
  lost: number;
  error?: unknown;
}

interface EncodedEvent {
  body: EventBody;
  json: string;
}

/**
 * Deliver events and report how many were lost. Never fails open and never
 * throws, so the caller can count every loss.
 */
export async function sendEvents(
  client: AxonPush,
  events: PreparedEvent[],
  signal: AbortSignal,
): Promise<BatchLoss> {
  const total: BatchLoss = { lost: 0 };
  const add = (loss: BatchLoss): void => {
    total.lost += loss.lost;
    if (loss.error !== undefined) total.error = loss.error;
  };
  let chunk: EncodedEvent[] = [];
  let bytes = 0;
  let environment = events[0]?.environment;
  const send = async (): Promise<void> => {
    if (chunk.length) add(await sendBatch(client, chunk, environment, signal));
    chunk = [];
    bytes = 0;
  };
  for (const event of events) {
    if (event.signal?.aborted) {
      add({ lost: 1, error: event.signal.reason });
      continue;
    }
    let json: string;
    try {
      json = JSON.stringify(event.body);
    } catch (error) {
      add({ lost: 1, error });
      continue;
    }
    const size = Buffer.byteLength(json) + 1;
    if (
      event.environment !== environment ||
      chunk.length >= MAX_BATCH_EVENTS ||
      bytes + size > MAX_BATCH_BYTES
    ) {
      await send();
      environment = event.environment;
    }
    chunk.push({ body: event.body, json });
    bytes += size;
  }
  await send();
  return total;
}

async function sendBatch(
  client: AxonPush,
  events: EncodedEvent[],
  environment: string | undefined,
  signal: AbortSignal,
): Promise<BatchLoss> {
  let pending = events;
  let lost = 0;
  let error: unknown;
  const maxRetries = client.settings.maxRetries;
  for (let attempt = 0; ; attempt++) {
    const batch = pending;
    try {
      const response = await client.invoke(
        createEventBatch,
        {
          body: { events: batch.map((event) => event.body) },
          bodySerializer: () => `{"events":[${batch.map((event) => event.json).join(",")}]}`,
          signal,
          ...(environment ? { headers: { "X-Axonpush-Environment": environment } } : {}),
        },
        { failOpen: false },
      );
      const results = response?.results;
      if (!results?.length) return { lost, error };
      const status = new Map(results.map((result) => [result.index, result]));
      pending = [];
      batch.forEach((event, index) => {
        const result = status.get(index);
        if (result?.status === "accepted") return;
        error = new AxonPushError(`event ${result?.errorCode ?? "not accepted"}`);
        if (result?.status === "retryable") pending.push(event);
        else lost++;
      });
      if (pending.length === 0) return { lost, error };
      if (attempt >= maxRetries) return { lost: lost + pending.length, error };
      await delay(RETRY_BACKOFF_MS[Math.min(attempt, RETRY_BACKOFF_MS.length - 1)], undefined, {
        signal,
      });
    } catch (failure) {
      if (batch.length === 1 || !refusedContent(failure))
        return { lost: lost + pending.length, error: failure };
      // One bad event fails the whole request; halve it to keep the good ones.
      const half = batch.length >> 1;
      const first = await sendBatch(client, batch.slice(0, half), environment, signal);
      const second = await sendBatch(client, batch.slice(half), environment, signal);
      return {
        lost: lost + first.lost + second.lost,
        error: second.error ?? first.error ?? error,
      };
    }
  }
}

function refusedContent(error: unknown): boolean {
  return error instanceof AxonPushError && [400, 413, 422].includes(error.statusCode ?? 0);
}
