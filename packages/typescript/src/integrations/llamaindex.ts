import type { AxonPush } from "../client.js";
import type { EventType } from "../index.js";
import type { TraceContext } from "../tracing.js";
import { coerceChannelId, type IntegrationConfig, initTrace, safePublish } from "./_base.js";
import {
  compact,
  jsonSafe,
  outputMessages,
  splitMessages,
  toMessage,
  usageAttributes,
} from "./_genai.js";

/**
 * LlamaIndex.TS instrumentation hooks.
 *
 * Wire each method into the corresponding callback in your `Settings`
 * or per-query `Callbacks` object. Each hook emits a single AxonPush
 * event tagged with `framework: "llamaindex"`.
 *
 * Tested against `llamaindex` 0.12. Install:
 *   npm install llamaindex
 */
export class AxonPushLlamaIndexHandler {
  private client: AxonPush;
  private channelId: string;
  private agentId: string;
  private trace: TraceContext;

  constructor(config: IntegrationConfig) {
    this.client = config.client;
    this.channelId = coerceChannelId(config.channelId);
    this.agentId = config.agentId ?? "llamaindex";
    this.trace = initTrace(config.traceId);
  }

  private emit(identifier: string, eventType: EventType, payload: Record<string, unknown>): void {
    void safePublish(this.client, this.channelId, identifier, eventType, payload, {
      agentId: this.agentId,
      agentName: this.agentId,
      trace: this.trace,
      metadata: { framework: "llamaindex" },
    });
  }

  onLLMStart(model?: string, promptCount?: number, messages?: unknown[]): void {
    const { input, system } = splitMessages(messages);
    this.emit(
      "llm.start",
      "agent.start",
      compact({
        model: model ?? "unknown",
        prompt_count: promptCount ?? messages?.length ?? 0,
        "gen_ai.request.model": model,
        "gen_ai.input.messages": input,
        "gen_ai.system_instructions": system,
      }),
    );
  }

  onLLMEnd(output?: unknown): void {
    const response = (output ?? {}) as Record<string, any>;
    const message =
      response && typeof response === "object" && response.message
        ? [{ ...toMessage(response.message), role: "assistant" }]
        : outputMessages(typeof output === "string" ? output : jsonSafe(output));
    this.emit(
      "llm.end",
      "agent.end",
      compact({
        "gen_ai.output.messages": message,
        ...usageAttributes(response.raw?.usage ?? response.usage),
      }),
    );
  }

  onLLMStream(token: string): void {
    this.emit("llm.token", "agent.llm.token", { token });
  }

  onEmbeddingStart(model?: string, textCount?: number): void {
    this.emit("embedding.start", "agent.tool_call.start", {
      model: model ?? "unknown",
      text_count: textCount ?? 0,
    });
  }

  onEmbeddingEnd(embeddingCount?: number): void {
    this.emit("embedding.end", "agent.tool_call.end", {
      embedding_count: embeddingCount ?? 0,
    });
  }

  onRetrieverStart(query: string): void {
    this.emit("retriever.query", "agent.tool_call.start", {
      query,
    });
  }

  onRetrieverEnd(nodeCount?: number): void {
    this.emit("retriever.result", "agent.tool_call.end", {
      node_count: nodeCount ?? 0,
    });
  }

  onQueryStart(query: string): void {
    this.emit("query.start", "agent.start", {
      query,
    });
  }

  onQueryEnd(response?: unknown): void {
    this.emit("query.end", "agent.end", {
      response: jsonSafe(response),
    });
  }
}
