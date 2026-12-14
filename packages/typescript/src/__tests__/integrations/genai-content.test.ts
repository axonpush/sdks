import { describe, expect, it } from "vitest";
import type { AxonPush } from "../../client.js";
import { axonPushADKCallbacks } from "../../integrations/google-adk.js";
import { AxonPushCallbackHandler } from "../../integrations/langchain.js";
import { AxonPushLangGraphHandler } from "../../integrations/langgraph.js";
import { AxonPushLlamaIndexHandler } from "../../integrations/llamaindex.js";
import { AxonPushMastraExporter, AxonPushMastraHooks } from "../../integrations/mastra.js";
import { AxonPushRunHooks } from "../../integrations/openai-agents.js";
import { axonPushMiddleware } from "../../integrations/vercel-ai.js";
import type { PublishParams } from "../../resources/events.js";

const long = "c".repeat(5_000);
const text = (content: string) => ({ type: "text", content });

function fake() {
  const published: PublishParams[] = [];
  const client = {
    events: {
      async publish(p: PublishParams) {
        published.push(p);
        return undefined;
      },
    },
  } as unknown as AxonPush;
  const payload = (identifier: string) =>
    published.find((p) => p.identifier === identifier)?.payload as Record<string, any>;
  return { client, published, payload };
}

async function settle(): Promise<void> {
  for (let i = 0; i < 5; i++) await Promise.resolve();
  await new Promise((r) => setTimeout(r, 0));
}

describe("full GenAI content under semconv names", () => {
  it("LangChain chat models, tools and results", async () => {
    const { client, payload } = fake();
    const handler = new AxonPushCallbackHandler({ client, channelId: "ch" });
    handler.handleChatModelStart(
      { name: "ChatOpenAI" },
      [
        [
          {
            lc: 1,
            type: "constructor",
            id: ["langchain_core", "messages", "SystemMessage"],
            kwargs: { content: long },
          },
          {
            lc: 1,
            type: "constructor",
            id: ["langchain_core", "messages", "HumanMessage"],
            kwargs: { content: long },
          },
        ],
      ],
      "run-1",
      undefined,
      {
        invocation_params: {
          model: "gpt-4o",
          tools: [
            {
              type: "function",
              function: { name: "lookup", description: "d", parameters: { type: "object" } },
            },
          ],
        },
      },
      undefined,
      { ls_provider: "openai" },
    );
    handler.handleLLMEnd(
      {
        generations: [
          [
            {
              text: long,
              generationInfo: { finish_reason: "tool_calls" },
              message: {
                lc: 1,
                type: "constructor",
                id: ["langchain_core", "messages", "AIMessage"],
                kwargs: {
                  content: long,
                  tool_calls: [{ id: "call_1", name: "lookup", args: { q: long } }],
                  usage_metadata: { input_tokens: 10, output_tokens: 20 },
                  response_metadata: { model_name: "gpt-4o-2024" },
                },
              },
            },
          ],
        ],
      },
      "run-1",
    );
    handler.handleToolStart(
      { name: "lookup" },
      JSON.stringify({ q: long }),
      "run-2",
      "run-1",
      undefined,
      undefined,
      undefined,
      "call_1",
    );
    handler.handleToolEnd(
      {
        lc: 1,
        type: "constructor",
        id: ["ToolMessage"],
        kwargs: { content: long, tool_call_id: "call_1" },
      },
      "run-2",
      "run-1",
    );
    await settle();

    const start = payload("llm.start");
    expect(start["gen_ai.request.model"]).toBe("gpt-4o");
    expect(start["gen_ai.provider.name"]).toBe("openai");
    expect(start["gen_ai.system_instructions"]).toEqual([text(long)]);
    expect(start["gen_ai.input.messages"]).toEqual([{ role: "user", parts: [text(long)] }]);
    expect(start["gen_ai.tool.definitions"]).toEqual([
      { type: "function", name: "lookup", description: "d", parameters: { type: "object" } },
    ]);

    const end = payload("llm.end");
    expect(end["gen_ai.output.messages"]).toEqual([
      {
        role: "assistant",
        finish_reason: "tool_calls",
        parts: [
          text(long),
          { type: "tool_call", id: "call_1", name: "lookup", arguments: { q: long } },
        ],
      },
    ]);
    expect(end["gen_ai.response.model"]).toBe("gpt-4o-2024");
    expect(end["gen_ai.usage.input_tokens"]).toBe(10);
    expect(end["gen_ai.usage.output_tokens"]).toBe(20);

    expect(payload("tool.lookup.start")).toMatchObject({
      "gen_ai.tool.name": "lookup",
      "gen_ai.tool.call.id": "call_1",
      "gen_ai.tool.call.arguments": { q: long },
    });
    expect(payload("tool.end")).toEqual({
      "gen_ai.tool.call.id": "call_1",
      "gen_ai.tool.call.result": long,
    });
  });

  it("LangChain text completion prompts", async () => {
    const { client, payload } = fake();
    new AxonPushCallbackHandler({ client, channelId: "ch" }).handleLLMStart({ name: "OpenAI" }, [
      long,
    ]);
    await settle();
    expect(payload("llm.start")["gen_ai.input.messages"]).toEqual([
      { role: "user", parts: [text(long)] },
    ]);
  });

  it("Vercel AI middleware", async () => {
    const { client, payload } = fake();
    const middleware = axonPushMiddleware({ client, channelId: "ch" });
    await middleware.wrapGenerate!({
      model: { modelId: "gpt-4o", provider: "openai.chat" },
      params: {
        prompt: [
          { role: "system", content: long },
          { role: "user", content: [{ type: "text", text: long }] },
        ],
        mode: {
          type: "regular",
          tools: [{ type: "function", name: "lookup", parameters: { type: "object" } }],
        },
      },
      doGenerate: async () => ({
        text: long,
        toolCalls: [
          {
            toolCallType: "function",
            toolCallId: "c1",
            toolName: "lookup",
            args: JSON.stringify({ q: long }),
          },
        ],
        finishReason: "tool-calls",
        usage: { promptTokens: 5, completionTokens: 6 },
      }),
    });
    await settle();
    const start = payload("llm.start");
    expect(start["gen_ai.system_instructions"]).toEqual([text(long)]);
    expect(start["gen_ai.input.messages"]).toEqual([{ role: "user", parts: [text(long)] }]);
    expect(start["gen_ai.tool.definitions"]).toEqual([
      { type: "function", name: "lookup", parameters: { type: "object" } },
    ]);
    const end = payload("llm.end");
    expect(end["gen_ai.output.messages"]).toEqual([
      {
        role: "assistant",
        finish_reason: "tool-calls",
        parts: [
          text(long),
          { type: "tool_call", id: "c1", name: "lookup", arguments: { q: long } },
        ],
      },
    ]);
    expect(end["gen_ai.usage.input_tokens"]).toBe(5);
    expect(end["gen_ai.usage.output_tokens"]).toBe(6);
  });

  it("OpenAI Agents run hooks", async () => {
    const { client, payload } = fake();
    const hooks = new AxonPushRunHooks({ client, channelId: "ch" });
    const agent = {
      name: "helper",
      model: "gpt-4o",
      instructions: long,
      tools: [{ name: "lookup", description: "d", parameters: { type: "object" } }],
    };
    await hooks.onAgentStart({}, agent);
    await hooks.onToolStart(
      {},
      agent,
      { name: "lookup" },
      { toolCall: { callId: "c1", arguments: JSON.stringify({ q: long }) } },
    );
    await hooks.onToolEnd({}, agent, { name: "lookup" }, long, { toolCall: { callId: "c1" } });
    await hooks.onHandoff({}, agent, { name: "refunds" });
    await hooks.onAgentEnd({}, agent, long);
    await settle();
    for (const id of ["tool.lookup.start", "tool.lookup.end", "agent.handoff"]) {
      expect(payload(id)["gen_ai.agent.name"]).toBe("helper");
    }
    expect(payload("agent.run.start")["gen_ai.system_instructions"]).toEqual([text(long)]);
    expect(payload("agent.run.start")["gen_ai.tool.definitions"]).toHaveLength(1);
    expect(payload("tool.lookup.start")["gen_ai.tool.call.arguments"]).toEqual({ q: long });
    expect(payload("tool.lookup.end")["gen_ai.tool.call.result"]).toBe(long);
    expect(payload("agent.run.end")["gen_ai.output.messages"]).toEqual([
      { role: "assistant", parts: [text(long)] },
    ]);
  });

  it("LangChain and Vercel AI events carry the agent name", async () => {
    const { client, published } = fake();
    const handler = new AxonPushCallbackHandler({ client, channelId: "ch", agentId: "support" });
    await handler.handleChainStart({ name: "chain" } as never, {}, "r1");
    const mw = axonPushMiddleware({ client, channelId: "ch", agentId: "writer" });
    await mw.wrapGenerate?.({
      doGenerate: async () => ({ text: "ok", finishReason: "stop", usage: {} }) as never,
      params: { prompt: [] } as never,
      model: { modelId: "m", provider: "p" } as never,
    } as never);
    await settle();
    expect(published.map((p) => p.agentName)).toEqual(
      expect.arrayContaining(["support", "writer"]),
    );
    expect(published.every((p) => p.agentName === p.agentId)).toBe(true);
  });

  it("LangGraph node and chain events share one trace", async () => {
    const { client, published } = fake();
    const handler = new AxonPushLangGraphHandler({ client, channelId: "ch" });
    handler.handleChainStart({ name: "graph" }, {}, "r1", undefined, [], {
      langgraph_node: "agent",
    });
    handler.handleChainEnd({}, "r1");
    await settle();
    expect(published.length).toBeGreaterThanOrEqual(3);
    expect(new Set(published.map((p) => p.traceId)).size).toBe(1);
  });

  it("Google ADK callbacks name the running agent", async () => {
    const { client, payload } = fake();
    const callbacks = axonPushADKCallbacks({ client, channelId: "ch" });
    callbacks.beforeAgent({ name: "assistant" });
    callbacks.beforeTool({ name: "lookup" }, { id: 1 });
    await settle();
    expect(payload("agent.start")["gen_ai.agent.name"]).toBe("assistant");
    expect(payload("tool.lookup.start")["gen_ai.agent.name"]).toBe("assistant");
  });

  it("Google ADK callbacks", async () => {
    const { client, payload } = fake();
    const callbacks = axonPushADKCallbacks({ client, channelId: "ch" });
    callbacks.beforeModel(
      { name: "gemini-2.5-pro" },
      {
        contents: [{ role: "user", parts: [{ text: long }] }],
        config: {
          systemInstruction: long,
          tools: [{ functionDeclarations: [{ name: "lookup", parameters: { type: "object" } }] }],
        },
      },
    );
    callbacks.afterModel(
      { name: "gemini-2.5-pro" },
      {
        content: {
          role: "model",
          parts: [
            { text: long },
            { functionCall: { id: "f1", name: "lookup", args: { q: long } } },
          ],
        },
        finishReason: "STOP",
        usageMetadata: { promptTokenCount: 7, candidatesTokenCount: 8, thoughtsTokenCount: 9 },
      },
    );
    callbacks.beforeTool({ name: "lookup" }, { q: long });
    callbacks.afterTool({ name: "lookup" }, { answer: long });
    await settle();
    expect(payload("llm.start")["gen_ai.input.messages"]).toEqual([
      { role: "user", parts: [text(long)] },
    ]);
    expect(payload("llm.start")["gen_ai.system_instructions"]).toEqual([text(long)]);
    expect(payload("llm.start")["gen_ai.tool.definitions"]).toEqual([
      { type: "function", name: "lookup", parameters: { type: "object" } },
    ]);
    const end = payload("llm.end");
    expect(end["gen_ai.output.messages"]).toEqual([
      {
        role: "assistant",
        finish_reason: "STOP",
        parts: [
          text(long),
          { type: "tool_call", id: "f1", name: "lookup", arguments: { q: long } },
        ],
      },
    ]);
    expect(end["gen_ai.usage.reasoning.output_tokens"]).toBe(9);
    expect(payload("tool.lookup.start")["gen_ai.tool.call.arguments"]).toEqual({ q: long });
    expect(payload("tool.lookup.end")["gen_ai.tool.call.result"]).toEqual({ answer: long });
  });

  it("LlamaIndex handler", async () => {
    const { client, payload } = fake();
    const handler = new AxonPushLlamaIndexHandler({ client, channelId: "ch" });
    handler.onLLMStart("gpt-4o", 1, [{ role: "user", content: long }]);
    handler.onLLMEnd({ message: { role: "assistant", content: long } });
    handler.onQueryStart(long);
    handler.onQueryEnd({ response: long });
    await settle();
    expect(payload("llm.start")["gen_ai.input.messages"]).toEqual([
      { role: "user", parts: [text(long)] },
    ]);
    expect(payload("llm.end")["gen_ai.output.messages"]).toEqual([
      { role: "assistant", parts: [text(long)] },
    ]);
    expect(payload("query.start").query).toBe(long);
    expect(payload("query.end").response).toEqual({ response: long });
  });

  it("Mastra model spans and legacy tool hooks", async () => {
    const { client, published, payload } = fake();
    await new AxonPushMastraExporter({ client, channelId: "ch" }).onTracingEvent({
      type: "span_ended",
      exportedSpan: {
        id: "b".repeat(16),
        traceId: "a".repeat(32),
        name: "llm",
        type: "model_generation",
        startTime: new Date(),
        endTime: new Date(),
        attributes: {
          model: "gpt-4o",
          provider: "openai",
          usage: { inputTokens: 1, outputTokens: 2 },
          finishReason: "stop",
        },
        input: { messages: [{ role: "user", content: long }] },
        output: { text: long },
      },
    } as never);
    const attrs = (published[0]!.payload as Record<string, any>).attributes;
    expect(attrs["gen_ai.input.messages"]).toEqual([{ role: "user", parts: [text(long)] }]);
    expect(attrs["gen_ai.output.messages"]).toEqual([
      { role: "assistant", finish_reason: "stop", parts: [text(long)] },
    ]);
    expect(attrs["gen_ai.usage.output_tokens"]).toBe(2);

    const hooks = new AxonPushMastraHooks({ client, channelId: "ch" });
    hooks.beforeToolUse("lookup", { q: long });
    hooks.afterToolUse("lookup", long);
    await settle();
    expect(payload("tool.lookup.start")["gen_ai.tool.call.arguments"]).toEqual({ q: long });
    expect(payload("tool.lookup.end")["gen_ai.tool.call.result"]).toBe(long);
  });
});
