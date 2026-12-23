import type { AxonPush } from "../../client.js";
import type { PublishParams } from "../../resources/events.js";
import { TraceContext } from "../../tracing.js";

export interface SentBatch {
  events: Record<string, unknown>[];
  bytes: number;
  environment?: string;
}

type Reply = (batch: SentBatch, attempt: number, signal: AbortSignal) => unknown;

/** A client whose transport is replaced, so the real publisher and batching run. */
export function makeFakeClient(reply: Reply = () => ({ results: [] })) {
  const published: PublishParams[] = [];
  const batches: SentBatch[] = [];
  const client = {
    settings: { maxRetries: 1 },
    getOrCreateTrace: (seed?: string) => new TraceContext(seed),
    events: {
      publish: async (params: PublishParams) => void published.push(params),
    },
    async invoke(_op: unknown, args: any, opts: { failOpen?: boolean }) {
      if (opts?.failOpen !== false) throw new Error("batches must not fail open");
      const raw = args.bodySerializer(args.body);
      const batch: SentBatch = {
        events: JSON.parse(raw).events,
        bytes: Buffer.byteLength(raw),
        environment: args.headers?.["X-Axonpush-Environment"],
      };
      batches.push(batch);
      const result = await reply(batch, batches.length, args.signal);
      for (const { channel_id: channelId, ...event } of batch.events)
        published.push({ ...event, channelId } as unknown as PublishParams);
      return result;
    },
  } as unknown as AxonPush;
  return { client, published, batches };
}
