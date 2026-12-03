import { describe, expect, it } from "vitest";
import type { AxonPush } from "../../client.js";
import { AxonPushAnthropicTracer } from "../../integrations/anthropic.js";
import type { PublishParams } from "../../resources/events.js";

function makeFakeClient() {
  const published: PublishParams[] = [];
  const client = {
    events: {
      async publish(p: PublishParams) {
        published.push(p);
        return undefined;
      },
    },
  } as unknown as AxonPush;
  return { client, published };
}

async function settle(): Promise<void> {
  for (let i = 0; i < 5; i++) await Promise.resolve();
  await new Promise((r) => setTimeout(r, 0));
}

describe("AxonPushAnthropicTracer", () => {
  it("captures usage tokens and stop_reason from createMessage", async () => {
    const { client, published } = makeFakeClient();
    const tracer = new AxonPushAnthropicTracer({ client, channelId: "ch-1" });

    const fakeAnthropic = {
      messages: {
        async create(_params: any) {
          return {
            content: [{ type: "text", text: "hi" }],
            stop_reason: "end_turn",
            usage: { input_tokens: 12, output_tokens: 7 },
          };
        },
      },
    };

    await tracer.createMessage(fakeAnthropic as any, {
      model: "claude-sonnet",
      messages: [{ role: "user", content: "hello" }],
    });
    await settle();

    const finish = published.find((p) => p.identifier === "conversation.turn.end");
    expect(finish).toBeDefined();
    const payload = finish?.payload as Record<string, unknown>;
    expect(payload["gen_ai.usage.input_tokens"]).toBe(12);
    expect(payload["gen_ai.usage.output_tokens"]).toBe(7);
    expect(payload["gen_ai.response.finish_reasons"]).toEqual(["end_turn"]);
    expect(payload.stop_reason).toBe("end_turn");
  });

  it("sends the full request, response and tool content under semconv names", async () => {
    const { client, published } = makeFakeClient();
    const tracer = new AxonPushAnthropicTracer({ client, channelId: "ch-1" });
    const long = "p".repeat(5_000);
    const tool = {
      name: "weather",
      description: "Look up weather",
      input_schema: { type: "object" },
    };
    const fakeAnthropic = {
      messages: {
        async create(_params: any) {
          return {
            model: "claude-sonnet-4",
            content: [
              { type: "text", text: long },
              { type: "tool_use", id: "tu_1", name: "weather", input: { city: long } },
            ],
            stop_reason: "tool_use",
            usage: {
              input_tokens: 1,
              output_tokens: 2,
              cache_read_input_tokens: 3,
              cache_creation_input_tokens: 4,
            },
          };
        },
      },
    };

    await tracer.createMessage(fakeAnthropic as any, {
      model: "claude-sonnet",
      system: long,
      tools: [tool],
      messages: [{ role: "user", content: long }],
    });
    tracer.sendToolResult("tu_1", { forecast: long });
    await settle();

    const start = published.find((p) => p.identifier === "conversation.turn")!.payload as any;
    expect(start["gen_ai.request.model"]).toBe("claude-sonnet");
    expect(start["gen_ai.provider.name"]).toBe("anthropic");
    expect(start["gen_ai.input.messages"]).toEqual([
      { role: "user", parts: [{ type: "text", content: long }] },
    ]);
    expect(start["gen_ai.system_instructions"]).toEqual([{ type: "text", content: long }]);
    expect(start["gen_ai.tool.definitions"]).toEqual([
      {
        type: "function",
        name: "weather",
        description: "Look up weather",
        parameters: { type: "object" },
      },
    ]);

    const end = published.find((p) => p.identifier === "conversation.turn.end")!.payload as any;
    expect(end["gen_ai.response.model"]).toBe("claude-sonnet-4");
    expect(end["gen_ai.output.messages"]).toEqual([
      {
        role: "assistant",
        finish_reason: "tool_use",
        parts: [
          { type: "text", content: long },
          { type: "tool_call", id: "tu_1", name: "weather", arguments: { city: long } },
        ],
      },
    ]);
    expect(end["gen_ai.usage.cache_read.input_tokens"]).toBe(3);
    expect(end["gen_ai.usage.cache_creation.input_tokens"]).toBe(4);

    const call = published.find((p) => p.identifier === "tool.weather.start")!.payload as any;
    expect(call["gen_ai.tool.call.id"]).toBe("tu_1");
    expect(call["gen_ai.tool.call.arguments"]).toEqual({ city: long });
    const result = published.find((p) => p.identifier === "tool.result")!.payload as any;
    expect(result["gen_ai.tool.call.result"]).toEqual({ forecast: long });
  });

  it("emits per-token events when streaming", async () => {
    const { client, published } = makeFakeClient();
    const tracer = new AxonPushAnthropicTracer({ client, channelId: "ch-1" });

    async function* fakeStream(): AsyncGenerator<Record<string, any>, void, void> {
      yield { type: "content_block_delta", delta: { type: "text_delta", text: "he" } };
      yield { type: "content_block_delta", delta: { type: "text_delta", text: "llo" } };
      yield {
        type: "message_delta",
        delta: { stop_reason: "end_turn" },
        usage: { input_tokens: 3, output_tokens: 2 },
      };
    }

    const fakeAnthropic = {
      messages: {
        stream(_params: any) {
          return fakeStream();
        },
      },
    };

    const events: unknown[] = [];
    for await (const ev of tracer.streamMessage(fakeAnthropic as any, { model: "x" })) {
      events.push(ev);
    }
    await settle();

    const tokens = published.filter((p) => p.identifier === "llm.token");
    expect(tokens).toHaveLength(2);
    const finish = published.find((p) => p.identifier === "conversation.turn.end");
    const payload = finish?.payload as Record<string, unknown>;
    expect(payload["gen_ai.usage.input_tokens"]).toBe(3);
    expect(payload["gen_ai.usage.output_tokens"]).toBe(2);
    expect(payload.stop_reason).toBe("end_turn");
    expect(payload["gen_ai.output.messages"]).toEqual([
      { role: "assistant", finish_reason: "end_turn", parts: [{ type: "text", content: "hello" }] },
    ]);
  });
});
