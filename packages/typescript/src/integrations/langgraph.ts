import type { AxonPush } from "../client.js";
import { coerceChannelId, type IntegrationConfig, safePublish } from "./_base.js";
import { jsonSafe } from "./_genai.js";
import { AxonPushCallbackHandler } from "./langchain.js";

/**
 * LangGraph callback handler.
 *
 * Extends {@link AxonPushCallbackHandler} with two extra events
 * (`graph.node.start` / `graph.node.end`) that record the per-node
 * traversal of a `StateGraph`. The callback uses LangChain's run-tree
 * `runId`/`parentRunId` for trace stitching.
 *
 * Node events share their root run's trace, so one graph run is one trace.
 * Tested against `@langchain/langgraph` 1.8.
 */
export class AxonPushLangGraphHandler extends AxonPushCallbackHandler {
  private _client: AxonPush;
  private _channelId: string;
  private _agentId: string;

  constructor(config: IntegrationConfig) {
    super({ ...config, agentId: config.agentId ?? "langgraph" });
    this._client = config.client;
    this._channelId = coerceChannelId(config.channelId);
    this._agentId = config.agentId ?? "langgraph";
  }

  override handleChainStart(
    serialized: Record<string, any>,
    inputs: Record<string, unknown>,
    runId?: string,
    parentRunId?: string,
    tags?: string[],
    metadata?: Record<string, unknown>,
    runType?: string,
    runName?: string,
  ): void {
    super.handleChainStart(
      serialized,
      inputs,
      runId,
      parentRunId,
      tags,
      metadata,
      runType,
      runName,
    );

    const nodeName =
      runName ||
      (typeof metadata?.langgraph_node === "string" ? (metadata.langgraph_node as string) : "") ||
      serialized?.name;
    if (nodeName) {
      void safePublish(
        this._client,
        this._channelId,
        "graph.node.start",
        "agent.start",
        { node_name: nodeName, inputs: jsonSafe(inputs) },
        {
          agentId: this._agentId,
          agentName: this._agentId,
          trace: this.traceFor(runId, parentRunId),
          metadata: {
            framework: "langgraph",
            node: nodeName,
            ...(runId ? { langchain_run_id: runId } : {}),
            ...(parentRunId ? { langchain_parent_run_id: parentRunId } : {}),
          },
        },
      );
    }
  }

  override handleChainEnd(
    outputs: Record<string, unknown>,
    runId?: string,
    parentRunId?: string,
  ): void {
    const trace = this.traceFor(runId, parentRunId);
    super.handleChainEnd(outputs, runId, parentRunId);

    void safePublish(
      this._client,
      this._channelId,
      "graph.node.end",
      "agent.end",
      { outputs: jsonSafe(outputs) },
      {
        agentId: this._agentId,
        agentName: this._agentId,
        trace,
        metadata: {
          framework: "langgraph",
          ...(runId ? { langchain_run_id: runId } : {}),
          ...(parentRunId ? { langchain_parent_run_id: parentRunId } : {}),
        },
      },
    );
  }
}
