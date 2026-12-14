import type { EventType } from "../index.js";
import { coerceChannelId, type IntegrationConfig, initTrace, safePublish } from "./_base.js";
import {
  compact,
  jsonSafe,
  splitMessages,
  systemInstructions,
  toMessage,
  toolDefinitions,
  usageAttributes,
} from "./_genai.js";

/**
 * Google Agent Development Kit (ADK) callbacks.
 *
 * Call these from an `LlmAgent`'s `beforeAgentCallback`,
 * `afterAgentCallback`, `beforeModelCallback`, `afterModelCallback`,
 * `beforeToolCallback` and `afterToolCallback` options. Events carry the
 * name of the agent most recently started, as `gen_ai.agent.name`.
 * Tested against `@google/adk` 2.6.
 */

interface ADKCallbacks {
  beforeAgent: (agent: any) => void;
  afterAgent: (agent: any, output: any) => void;
  beforeModel: (model: any, params: any) => void;
  afterModel: (model: any, response: any) => void;
  beforeTool: (tool: any, input: any) => void;
  afterTool: (tool: any, output: any) => void;
}

export function axonPushADKCallbacks(config: IntegrationConfig): ADKCallbacks {
  const client = config.client;
  const channelId = coerceChannelId(config.channelId);
  const agentId = config.agentId ?? "google-adk";
  const trace = initTrace(config.traceId);
  let agentName: string | undefined;

  function emit(identifier: string, eventType: EventType, payload: Record<string, unknown>): void {
    const body = agentName ? { "gen_ai.agent.name": agentName, ...payload } : payload;
    void safePublish(client, channelId, identifier, eventType, body, {
      agentId,
      trace,
      metadata: { framework: "google-adk" },
    });
  }

  return {
    beforeAgent(agent) {
      if (agent?.name) agentName = agent.name;
      emit("agent.start", "agent.start", {
        agent_name: agent?.name ?? "unknown",
      });
    },

    afterAgent(agent, output) {
      emit("agent.end", "agent.end", {
        agent_name: agent?.name ?? "unknown",
        output: jsonSafe(output),
      });
    },

    beforeModel(model, params) {
      const name = model?.modelId ?? model?.name ?? params?.model ?? "unknown";
      const { input, system } = splitMessages(params?.contents ?? params?.messages);
      emit(
        "llm.start",
        "agent.start",
        compact({
          model: name,
          "gen_ai.operation.name": "chat",
          "gen_ai.provider.name": "gcp.gemini",
          "gen_ai.request.model": name,
          "gen_ai.input.messages": input,
          "gen_ai.system_instructions":
            systemInstructions(params?.config?.systemInstruction) ?? system,
          "gen_ai.tool.definitions": toolDefinitions(params?.config?.tools ?? params?.tools),
        }),
      );
    },

    afterModel(model, response) {
      const name = model?.modelId ?? model?.name ?? "unknown";
      const reason = response?.finishReason;
      const output = response?.content
        ? [
            compact({
              ...toMessage(response.content),
              role: "assistant",
              finish_reason: reason === undefined ? undefined : String(reason),
            }),
          ]
        : undefined;
      emit(
        "llm.end",
        "agent.end",
        compact({
          model: name,
          "gen_ai.response.model": response?.modelVersion ?? name,
          "gen_ai.response.finish_reasons": reason === undefined ? undefined : [String(reason)],
          "gen_ai.output.messages": output ?? jsonSafe(response),
          ...usageAttributes(response?.usageMetadata),
        }),
      );
    },

    beforeTool(tool, input) {
      const toolName = tool?.name ?? "unknown";
      emit(`tool.${toolName}.start`, "agent.tool_call.start", {
        tool_name: toolName,
        "gen_ai.tool.name": toolName,
        "gen_ai.tool.call.arguments": jsonSafe(input),
      });
    },

    afterTool(tool, output) {
      const toolName = tool?.name ?? "unknown";
      emit(`tool.${toolName}.end`, "agent.tool_call.end", {
        tool_name: toolName,
        "gen_ai.tool.name": toolName,
        "gen_ai.tool.call.result": jsonSafe(output),
      });
    },
  };
}
