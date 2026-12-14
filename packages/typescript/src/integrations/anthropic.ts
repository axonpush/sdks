import type { AxonPush } from "../client.js";
import type { EventType } from "../index.js";
import type { TraceContext } from "../tracing.js";
import { coerceChannelId, type IntegrationConfig, initTrace, safePublish } from "./_base.js";
import {
  compact,
  jsonSafe,
  outputMessages,
  parseArguments,
  splitMessages,
  systemInstructions,
  toolDefinitions,
  usageAttributes,
} from "./_genai.js";

/**
 * Anthropic SDK tracer.
 *
 * Wraps `messages.create()` calls and emits AxonPush events for the
 * conversation turn (full request and response content), the model's
 * tool_use blocks, and any tool results the caller forwards via
 * {@link sendToolResult}.
 *
 * Tested against `@anthropic-ai/sdk@^0.30` and the Messages API
 * streaming surface (`messages.stream({...})`).
 *
 * Install:
 *   npm install @anthropic-ai/sdk
 */

export class AxonPushAnthropicTracer {
  private client: AxonPush;
  private channelId: string;
  private agentId: string;
  private trace: TraceContext;

  constructor(config: IntegrationConfig) {
    this.client = config.client;
    this.channelId = coerceChannelId(config.channelId);
    this.agentId = config.agentId ?? "claude";
    this.trace = initTrace(config.traceId);
  }

  private emit(identifier: string, eventType: EventType, payload: Record<string, unknown>): void {
    void safePublish(this.client, this.channelId, identifier, eventType, payload, {
      agentId: this.agentId,
      agentName: this.agentId,
      trace: this.trace,
      metadata: { framework: "anthropic" },
    });
  }

  private emitStart(params: Record<string, any>, streaming: boolean): void {
    const { input, system } = splitMessages(params.messages);
    this.emit(
      "conversation.turn",
      "agent.start",
      compact({
        model: params.model,
        message_count: params.messages?.length ?? 0,
        streaming: streaming || undefined,
        "gen_ai.operation.name": "chat",
        "gen_ai.provider.name": "anthropic",
        "gen_ai.request.model": params.model,
        "gen_ai.input.messages": input,
        "gen_ai.system_instructions": systemInstructions(params.system) ?? system,
        "gen_ai.tool.definitions": toolDefinitions(params.tools),
      }),
    );
  }

  /**
   * Wrap `client.messages.create(...)`. Emits `agent.start` / `agent.end`
   * with the full request and response content, token usage and stop
   * reason, plus one event per tool use in the response.
   */
  async createMessage(anthropicClient: any, params: Record<string, any>): Promise<any> {
    this.emitStart(params, false);
    const response = await anthropicClient.messages.create(params);
    this.processResponse(response);
    this.emitFinish(response);
    return response;
  }

  /**
   * Wrap a streaming `messages.stream(...)` call. Tokens are forwarded
   * via the returned async iterator after recording each delta as an
   * `agent.llm.token` event. The response is assembled from the stream and
   * recorded in full when it ends.
   */
  async *streamMessage(
    anthropicClient: any,
    params: Record<string, any>,
  ): AsyncGenerator<unknown, void, void> {
    this.emitStart(params, true);

    const stream = anthropicClient.messages.stream
      ? anthropicClient.messages.stream(params)
      : await anthropicClient.messages.create({ ...params, stream: true });

    let message: Record<string, any> | undefined;
    const blocks: Record<string, any>[] = [];
    const json: string[] = [];
    for await (const event of stream as AsyncIterable<Record<string, any>>) {
      if (event.type === "message_start" && event.message) {
        message = { ...event.message };
      } else if (event.type === "content_block_start") {
        blocks[event.index ?? 0] = { ...event.content_block };
      } else if (event.type === "content_block_delta") {
        const index = event.index ?? 0;
        blocks[index] ??= { type: "text", text: "" };
        const block = blocks[index];
        const delta = event.delta ?? {};
        if (delta.type === "text_delta") {
          block.text = (block.text ?? "") + delta.text;
          this.emit("llm.token", "agent.llm.token", { token: delta.text });
        } else if (delta.type === "input_json_delta") {
          json[index] = (json[index] ?? "") + delta.partial_json;
        } else if (delta.type === "thinking_delta") {
          block.thinking = (block.thinking ?? "") + delta.thinking;
        }
      } else if (event.type === "message_delta") {
        message = {
          ...message,
          stop_reason: event.delta?.stop_reason ?? message?.stop_reason,
          usage: { ...(message?.usage ?? {}), ...(event.usage ?? {}) },
        };
      } else if (event.type === "message_stop" && event.message) {
        message = { ...event.message };
      }
      yield event;
    }

    json.forEach((text, index) => {
      if (text && blocks[index]) blocks[index].input = parseArguments(text);
    });
    if (message) {
      if (blocks.length) message.content = blocks.filter(Boolean);
      this.processResponse(message);
      this.emitFinish(message);
    }
  }

  sendToolResult(toolUseId: string, result: unknown): void {
    this.emit("tool.result", "agent.tool_call.end", {
      tool_use_id: toolUseId,
      "gen_ai.tool.call.id": toolUseId,
      "gen_ai.tool.call.result": jsonSafe(result),
    });
  }

  private processResponse(response: any): void {
    for (const block of response?.content ?? []) {
      if (block.type === "tool_use") {
        this.emit(`tool.${block.name}.start`, "agent.tool_call.start", {
          tool_name: block.name,
          tool_use_id: block.id,
          "gen_ai.tool.name": block.name,
          "gen_ai.tool.call.id": block.id,
          "gen_ai.tool.call.arguments": jsonSafe(block.input),
        });
      }
    }
  }

  private emitFinish(response: Record<string, any>): void {
    this.emit(
      "conversation.turn.end",
      "agent.end",
      compact({
        stop_reason: response.stop_reason,
        "gen_ai.response.id": response.id,
        "gen_ai.response.model": response.model,
        "gen_ai.response.finish_reasons": response.stop_reason
          ? [String(response.stop_reason)]
          : undefined,
        "gen_ai.output.messages": response.content
          ? outputMessages(response.content, response.stop_reason)
          : undefined,
        ...usageAttributes(response.usage),
      }),
    );
  }
}
