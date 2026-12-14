import type { EventType } from "../index.js";
import { coerceChannelId, type IntegrationConfig, initTrace, safePublish } from "./_base.js";
import {
  compact,
  outputMessages,
  splitMessages,
  toolDefinitions,
  usageAttributes,
} from "./_genai.js";

/**
 * Vercel AI SDK middleware factory.
 *
 * Returns a `LanguageModelMiddleware` you can pass to `wrapLanguageModel`
 * (`ai` package) to record `generateText` / `streamText` lifecycles.
 *
 * Tested against `ai@^4`. Install:
 *   npm install ai
 *
 * Usage:
 *   const wrapped = wrapLanguageModel({
 *     model: openai('gpt-4o'),
 *     middleware: axonPushMiddleware({ client, channelId: '...' }),
 *   });
 */

interface LanguageModelMiddleware {
  wrapGenerate?: (opts: any) => Promise<any>;
  wrapStream?: (opts: any) => Promise<any>;
}

export function axonPushMiddleware(config: IntegrationConfig): LanguageModelMiddleware {
  const client = config.client;
  const channelId = coerceChannelId(config.channelId);
  const agentId = config.agentId ?? "vercel-ai";
  const trace = initTrace(config.traceId);

  function emit(identifier: string, eventType: EventType, payload: Record<string, unknown>): void {
    void safePublish(client, channelId, identifier, eventType, payload, {
      agentId,
      agentName: agentId,
      trace,
      metadata: { framework: "vercel-ai" },
    });
  }

  function request(opts: any, streaming: boolean): Record<string, unknown> {
    const params = opts.params ?? {};
    const { input, system } = splitMessages(params.prompt);
    return compact({
      model: opts.model?.modelId,
      streaming: streaming || undefined,
      "gen_ai.operation.name": "chat",
      "gen_ai.provider.name": opts.model?.provider,
      "gen_ai.request.model": opts.model?.modelId,
      "gen_ai.input.messages": input,
      "gen_ai.system_instructions": system,
      "gen_ai.tool.definitions": toolDefinitions(params.tools ?? params.mode?.tools),
    });
  }

  function finish(
    opts: any,
    content: unknown[],
    finishReason: unknown,
    usage: unknown,
    response?: any,
  ) {
    emit(
      "llm.end",
      "agent.end",
      compact({
        model: opts.model?.modelId,
        usage,
        finish_reason: finishReason,
        "gen_ai.response.model": response?.modelId ?? opts.model?.modelId,
        "gen_ai.response.id": response?.id,
        "gen_ai.response.finish_reasons":
          finishReason === undefined ? undefined : [String(finishReason)],
        "gen_ai.output.messages": outputMessages(content, finishReason),
        ...usageAttributes(usage),
      }),
    );
  }

  return {
    async wrapGenerate(opts) {
      emit("llm.start", "agent.start", request(opts, false));
      const result = await opts.doGenerate();
      const content = Array.isArray(result.content)
        ? result.content
        : [
            ...(result.reasoning ? [{ type: "reasoning", text: result.reasoning }] : []),
            ...(result.text ? [result.text] : []),
            ...(result.toolCalls ?? []).map((call: any) => ({ type: "tool-call", ...call })),
          ];
      finish(opts, content, result.finishReason, result.usage, result.response);
      return result;
    },

    async wrapStream(opts) {
      emit("llm.start", "agent.start", request(opts, true));

      const result = await opts.doStream();
      const originalStream = result.stream;
      let text = "";
      let reasoning = "";
      const calls: unknown[] = [];
      let response: any;

      const transform = new TransformStream({
        transform(chunk, controller) {
          if (chunk.type === "text-delta") {
            const delta = chunk.textDelta ?? chunk.delta ?? "";
            text += delta;
            emit("llm.token", "agent.llm.token", { token: delta });
          } else if (chunk.type === "reasoning" || chunk.type === "reasoning-delta") {
            reasoning += chunk.textDelta ?? chunk.delta ?? "";
          } else if (chunk.type === "tool-call") {
            calls.push(chunk);
          } else if (chunk.type === "response-metadata") {
            response = chunk;
          } else if (chunk.type === "finish") {
            const content = [
              ...(reasoning ? [{ type: "reasoning", text: reasoning }] : []),
              ...(text ? [text] : []),
              ...calls,
            ];
            finish(opts, content, chunk.finishReason, chunk.usage, response);
          }
          controller.enqueue(chunk);
        },
      });

      return {
        ...result,
        stream: originalStream.pipeThrough(transform),
      };
    },
  };
}
