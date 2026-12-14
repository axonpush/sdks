import type { AxonPush } from "../client.js";
import type { EventType } from "../index.js";
import type { TraceContext } from "../tracing.js";
import {
  coerceChannelId,
  deriveModelName,
  deriveRunnableName,
  extractRunMetadata,
  type IntegrationConfig,
  initTrace,
  safePublish,
} from "./_base.js";
import { exceptionPayload } from "./_exceptions.js";
import {
  jsonSafe,
  langchainChatInput,
  langchainOutput,
  parseArguments,
  toolResult,
} from "./_genai.js";
import { type DeclaredTaskGoal, FrameworkTaskLifecycle } from "./_task_lifecycle.js";

/**
 * LangChain.js callback handler.
 *
 * Subclasses LangChain's loose callback interface — register an
 * instance via `runManager.callbacks.push(handler)` or supply through
 * the `callbacks` option on a chain/LLM constructor.
 *
 * The handler maps LangChain's `runId` / `parentRunId` to AxonPush
 * trace metadata so that traces stitched across LangChain's own runtree
 * remain navigable in the AxonPush UI.
 *
 * Tested against `langchain@^0.3` / `@langchain/core@^0.3`. Install:
 *   npm install @langchain/core
 */
export class AxonPushCallbackHandler {
  name = "AxonPushCallbackHandler";

  private client: AxonPush;
  private channelId: string;
  private agentId: string;
  protected trace: TraceContext;
  private baseMeta: Record<string, unknown>;
  private tasks: FrameworkTaskLifecycle;

  constructor(config: IntegrationConfig & { taskGoal?: DeclaredTaskGoal }) {
    this.client = config.client;
    this.channelId = coerceChannelId(config.channelId);
    this.agentId = config.agentId ?? "langchain";
    this.trace = initTrace(config.traceId);
    this.baseMeta = { framework: "langchain" };
    this.tasks = new FrameworkTaskLifecycle(config.taskGoal, "langchain");
  }

  private emit(
    identifier: string,
    eventType: EventType,
    payload: Record<string, unknown>,
    runId?: string,
    parentRunId?: string,
    extraMeta?: Record<string, unknown>,
  ): void {
    const meta = { ...this.baseMeta } as Record<string, unknown>;
    if (runId) meta.langchain_run_id = runId;
    if (parentRunId) meta.langchain_parent_run_id = parentRunId;
    if (extraMeta) Object.assign(meta, extraMeta);
    Object.assign(meta, this.tasks.metadata(runId, parentRunId));

    void safePublish(this.client, this.channelId, identifier, eventType, payload, {
      agentId: this.agentId,
      agentName: this.agentId,
      trace: this.trace,
      metadata: meta,
    });
  }

  handleChainStart(
    serialized: Record<string, any>,
    inputs: Record<string, unknown>,
    runId?: string,
    parentRunId?: string,
    tags?: string[],
    metadata?: Record<string, unknown>,
    runType?: string,
    runName?: string,
  ): void {
    const task = this.tasks.start(runId, parentRunId, {
      name: deriveRunnableName(serialized, runName, metadata),
      input: inputs,
      metadata,
    });
    if (task) this.emit(task.identifier, "custom", task.payload, runId, parentRunId, task.metadata);
    this.emit(
      "chain.start",
      "agent.start",
      {
        chain_type: deriveRunnableName(serialized, runName, metadata),
        inputs: jsonSafe(inputs),
      },
      runId,
      parentRunId,
      extractRunMetadata(tags, metadata, runType),
    );
  }

  handleChainEnd(outputs: Record<string, unknown>, runId?: string, parentRunId?: string): void {
    this.emit("chain.end", "agent.end", { outputs: jsonSafe(outputs) }, runId, parentRunId);
    const task = this.tasks.finish(runId, "succeeded");
    if (task) this.emit(task.identifier, "custom", task.payload, runId, parentRunId, task.metadata);
  }

  handleChainError(err: Error, runId?: string, parentRunId?: string): void {
    this.emit("chain.error", "agent.error", exceptionPayload(err), runId, parentRunId);
    const task = this.tasks.finish(runId, "failed");
    if (task) this.emit(task.identifier, "custom", task.payload, runId, parentRunId, task.metadata);
  }

  handleLLMStart(
    serialized: Record<string, any>,
    prompts: string[],
    runId?: string,
    parentRunId?: string,
    extraParams?: Record<string, unknown>,
    tags?: string[],
    metadata?: Record<string, unknown>,
    runName?: string,
  ): void {
    this.emit(
      "llm.start",
      "agent.start",
      compactRequest(serialized, extraParams, "text_completion", {
        "gen_ai.input.messages": prompts.map((prompt) => ({
          role: "user",
          parts: [{ type: "text", content: prompt }],
        })),
      }),
      runId,
      parentRunId,
      {
        ...extractRunMetadata(tags, metadata, "llm"),
        ...(runName ? { run_name: runName } : {}),
      },
    );
  }

  handleChatModelStart(
    serialized: Record<string, any>,
    messages: unknown[][],
    runId?: string,
    parentRunId?: string,
    extraParams?: Record<string, unknown>,
    tags?: string[],
    metadata?: Record<string, unknown>,
    runName?: string,
  ): void {
    this.emit(
      "llm.start",
      "agent.start",
      compactRequest(
        serialized,
        extraParams,
        "chat",
        langchainChatInput(messages, extraParams),
        metadata,
      ),
      runId,
      parentRunId,
      {
        ...extractRunMetadata(tags, metadata, "llm"),
        ...(runName ? { run_name: runName } : {}),
      },
    );
  }

  handleLLMEnd(output: { generations?: any[] }, runId?: string, parentRunId?: string): void {
    this.emit("llm.end", "agent.end", langchainOutput(output), runId, parentRunId);
  }

  handleLLMNewToken(token: string, _idx?: any, runId?: string, parentRunId?: string): void {
    this.emit("llm.token", "agent.llm.token", { token }, runId, parentRunId);
  }

  handleToolStart(
    serialized: Record<string, any>,
    input: string,
    runId?: string,
    parentRunId?: string,
    _tags?: string[],
    _metadata?: Record<string, unknown>,
    _runName?: string,
    toolCallId?: string,
  ): void {
    const toolName = serialized?.name ?? "unknown";
    const payload: Record<string, unknown> = {
      tool_name: toolName,
      "gen_ai.tool.name": toolName,
      "gen_ai.tool.call.arguments": parseArguments(input),
    };
    if (toolCallId) payload["gen_ai.tool.call.id"] = toolCallId;
    this.emit(`tool.${toolName}.start`, "agent.tool_call.start", payload, runId, parentRunId);
  }

  handleToolEnd(output: unknown, runId?: string, parentRunId?: string): void {
    this.emit("tool.end", "agent.tool_call.end", toolResult(output), runId, parentRunId);
  }

  handleToolError(err: Error, runId?: string, parentRunId?: string): void {
    this.emit("tool.error", "agent.error", exceptionPayload(err), runId, parentRunId);
  }

  handleLLMError(err: Error, runId?: string, parentRunId?: string): void {
    this.emit("llm.error", "agent.error", exceptionPayload(err), runId, parentRunId);
  }
}

function compactRequest(
  serialized: Record<string, any>,
  extraParams: Record<string, unknown> | undefined,
  operation: string,
  content: Record<string, unknown>,
  metadata?: Record<string, unknown>,
): Record<string, unknown> {
  const model = deriveModelName(serialized, extraParams);
  const payload: Record<string, unknown> = {
    model,
    "gen_ai.operation.name": operation,
    "gen_ai.request.model": model,
    ...content,
  };
  const provider = metadata?.ls_provider;
  if (typeof provider === "string" && provider) payload["gen_ai.provider.name"] = provider;
  return payload;
}
