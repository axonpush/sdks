import type { AxonPush } from "../client.js";
import { taskMetadata } from "../evidence-context.js";
import type { EventType } from "../index.js";
import type { TraceContext } from "../tracing.js";
import { coerceChannelId, type IntegrationConfig, initTrace, safePublish } from "./_base.js";
import { compact, jsonSafe, outputMessages, parseArguments, toolDefinitions } from "./_genai.js";
import { runDeclaredTask } from "./_task_lifecycle.js";

/**
 * OpenAI Agents JS run hooks.
 *
 * Forward a `Runner`'s `agent_start`, `agent_end`, `agent_tool_start`,
 * `agent_tool_end` and `agent_handoff` events to `onAgentStart`,
 * `onAgentEnd`, `onToolStart`, `onToolEnd` and `onHandoff`. Each handler
 * maps the framework's lifecycle to a single axonpush event tagged
 * `framework: "openai-agents"`. Tested against `@openai/agents` 0.23.
 */
export class AxonPushRunHooks {
  private client: AxonPush;
  private channelId: string;
  private defaultAgentId: string;
  private trace: TraceContext;

  constructor(config: IntegrationConfig) {
    this.client = config.client;
    this.channelId = coerceChannelId(config.channelId);
    this.defaultAgentId = config.agentId ?? "openai-agent";
    this.trace = initTrace(config.traceId);
  }

  private emit(
    identifier: string,
    eventType: EventType,
    payload: Record<string, unknown>,
    agentId?: string,
  ): void {
    void safePublish(this.client, this.channelId, identifier, eventType, payload, {
      agentId: agentId ?? this.defaultAgentId,
      trace: this.trace,
      metadata: { framework: "openai-agents", ...taskMetadata() },
    });
  }

  /** Await the complete Runner.run call here. Agent handoffs do not close the root task. */
  task<T>(goal: string, run: (taskId: string) => Promise<T>): Promise<T> {
    return runDeclaredTask(
      goal,
      (event) => {
        void safePublish(this.client, this.channelId, event.identifier, "custom", event.payload, {
          agentId: this.defaultAgentId,
          trace: this.trace,
          metadata: { framework: "openai-agents", ...event.metadata },
        });
      },
      run,
    );
  }

  async onAgentStart(_context: unknown, agent: any): Promise<void> {
    const name = agent?.name ?? this.defaultAgentId;
    const model = typeof agent?.model === "string" ? agent.model : agent?.model?.model;
    this.emit(
      "agent.run.start",
      "agent.start",
      compact({
        agent_name: name,
        model: agent?.model,
        "gen_ai.operation.name": "invoke_agent",
        "gen_ai.agent.name": name,
        "gen_ai.request.model": typeof model === "string" ? model : undefined,
        "gen_ai.system_instructions":
          typeof agent?.instructions === "string" && agent.instructions
            ? [{ type: "text", content: agent.instructions }]
            : undefined,
        "gen_ai.tool.definitions": toolDefinitions(agent?.tools),
      }),
      name,
    );
  }

  async onAgentEnd(_context: unknown, agent: any, output: string): Promise<void> {
    const name = agent?.name ?? this.defaultAgentId;
    this.emit(
      "agent.run.end",
      "agent.end",
      compact({
        agent_name: name,
        "gen_ai.agent.name": name,
        "gen_ai.output.messages":
          output === undefined || output === null
            ? undefined
            : outputMessages(typeof output === "string" ? output : jsonSafe(output)),
      }),
      name,
    );
  }

  async onToolStart(_context: unknown, agent: any, tool: any, details?: any): Promise<void> {
    const agentName = agent?.name ?? "openai-agent";
    const toolName = tool?.name ?? "unknown";
    const call = details?.toolCall;
    this.emit(
      `tool.${toolName}.start`,
      "agent.tool_call.start",
      compact({
        tool_name: toolName,
        agent_name: agentName,
        "gen_ai.agent.name": agentName,
        "gen_ai.tool.name": toolName,
        "gen_ai.tool.call.id": call?.callId ?? call?.id,
        "gen_ai.tool.call.arguments":
          call?.arguments === undefined ? undefined : parseArguments(call.arguments),
      }),
      agentName,
    );
  }

  async onToolEnd(
    _context: unknown,
    agent: any,
    tool: any,
    result: unknown,
    details?: any,
  ): Promise<void> {
    const agentName = agent?.name ?? "openai-agent";
    const toolName = tool?.name ?? "unknown";
    const call = details?.toolCall;
    this.emit(
      `tool.${toolName}.end`,
      "agent.tool_call.end",
      compact({
        tool_name: toolName,
        agent_name: agentName,
        "gen_ai.agent.name": agentName,
        "gen_ai.tool.name": toolName,
        "gen_ai.tool.call.id": call?.callId ?? call?.id,
        "gen_ai.tool.call.result": jsonSafe(result),
      }),
      agentName,
    );
  }

  async onHandoff(_context: unknown, fromAgent: any, toAgent: any): Promise<void> {
    const fromName = fromAgent?.name ?? "openai-agent";
    const toName = toAgent?.name ?? "openai-agent";
    this.emit(
      "agent.handoff",
      "agent.handoff",
      { from_agent: fromName, to_agent: toName, "gen_ai.agent.name": fromName },
      fromName,
    );
  }
}
