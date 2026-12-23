import { describe, expect, it } from "vitest";
import { AxonPushCallbackHandler } from "../../integrations/langchain.js";
import { AxonPushLangGraphHandler } from "../../integrations/langgraph.js";
import { makeFakeClient } from "../helpers/fake-client.js";

async function run(
  Handler: typeof AxonPushCallbackHandler | typeof AxonPushLangGraphHandler,
  traceId?: string,
) {
  const { client, published } = makeFakeClient();
  const handler = new Handler({
    client,
    channelId: "ch",
    mode: "sync",
    ...(traceId ? { traceId } : {}),
  });
  const chain = { id: ["chain"] };
  for (const root of ["r1", "r2"]) {
    handler.handleChainStart(chain, {}, root, undefined, [], { langgraph_node: "plan" });
    handler.handleLLMStart({ id: ["llm"] }, ["hi"], `${root}-llm`, root);
    handler.handleLLMEnd({ generations: [] }, `${root}-llm`, root);
    handler.handleChainEnd({}, root);
  }
  await new Promise((resolve) => setTimeout(resolve, 10));
  const half = published.length / 2;
  return [published.slice(0, half), published.slice(half)].map(
    (events) => new Set(events.map((event) => event.traceId)),
  );
}

describe.each([
  ["LangChain", AxonPushCallbackHandler],
  ["LangGraph", AxonPushLangGraphHandler],
] as const)("%s traces", (_name, Handler) => {
  it("gives each root run one trace of its own", async () => {
    const [first, second] = await run(Handler);
    expect(first?.size).toBe(1);
    expect(second?.size).toBe(1);
    expect([...first!][0]).not.toBe([...second!][0]);
  });

  it("keeps every run in an explicit trace", async () => {
    const [first, second] = await run(Handler, "a".repeat(32));
    expect([...first!, ...second!]).toEqual(["a".repeat(32), "a".repeat(32)]);
  });
});
