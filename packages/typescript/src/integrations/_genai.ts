/**
 * Converters from framework message shapes to the OTel GenAI semantic
 * convention JSON shapes (`gen_ai.input.messages`, `gen_ai.output.messages`,
 * `gen_ai.system_instructions`, `gen_ai.tool.definitions`). Content is kept in
 * full; blocks with no semconv equivalent are kept as their original object.
 */

type Obj = Record<string, any>;
export type Part = Obj;
export interface Message {
  role: string;
  parts: Part[];
  finish_reason?: string;
}

const isObj = (value: unknown): value is Obj =>
  typeof value === "object" && value !== null && !Array.isArray(value);

/** JSON round trip so the value matches what goes on the wire, with no truncation. */
export function jsonSafe(value: unknown): unknown {
  if (value === undefined) return undefined;
  try {
    const text = JSON.stringify(value, (_k, v) => (typeof v === "bigint" ? v.toString() : v));
    return text === undefined ? String(value) : JSON.parse(text);
  } catch {
    return String(value);
  }
}

/** Parse a JSON-encoded argument string; anything else is returned as given. */
export function parseArguments(value: unknown): unknown {
  if (typeof value !== "string") return jsonSafe(value);
  try {
    return JSON.parse(value);
  } catch {
    return value;
  }
}

/** Drop undefined and null values so payloads only carry what is known. */
export function compact(payload: Obj): Obj {
  return Object.fromEntries(
    Object.entries(payload).filter(([, value]) => value !== undefined && value !== null),
  );
}

export function toPart(block: unknown): Part {
  if (typeof block === "string") return { type: "text", content: block };
  if (!isObj(block)) return { type: "text", content: String(block) };
  if (typeof block.text === "string" && (block.type === "text" || block.type === undefined))
    return { type: "text", content: block.text };
  switch (block.type) {
    case "tool_use":
      return { type: "tool_call", id: block.id, name: block.name, arguments: block.input };
    case "tool-call":
      return {
        type: "tool_call",
        id: block.toolCallId,
        name: block.toolName,
        arguments: parseArguments(block.input ?? block.args),
      };
    case "tool_result":
      return { type: "tool_call_response", id: block.tool_use_id, response: block.content };
    case "tool-result":
      return {
        type: "tool_call_response",
        id: block.toolCallId,
        response: jsonSafe(block.output ?? block.result),
      };
    case "thinking":
      return { type: "reasoning", content: block.thinking };
    case "reasoning":
      return { type: "reasoning", content: block.text ?? block.reasoning };
  }
  if (isObj(block.functionCall))
    return {
      type: "tool_call",
      id: block.functionCall.id,
      name: block.functionCall.name,
      arguments: block.functionCall.args,
    };
  if (isObj(block.functionResponse))
    return {
      type: "tool_call_response",
      id: block.functionResponse.id,
      response: block.functionResponse.response,
    };
  return jsonSafe(block) as Part;
}

export function toParts(content: unknown): Part[] {
  if (content === undefined || content === null) return [];
  if (Array.isArray(content)) return content.map(toPart);
  return [toPart(content)];
}

const LANGCHAIN_ROLES: Record<string, string> = {
  human: "user",
  ai: "assistant",
  system: "system",
  tool: "tool",
  function: "tool",
  developer: "system",
};

function langchainType(message: Obj): string | undefined {
  for (const method of ["getType", "_getType"]) {
    if (typeof message[method] === "function") {
      try {
        return String(message[method]());
      } catch {}
    }
  }
  if (Array.isArray(message.id) && message.lc === 1) {
    const name = String(message.id[message.id.length - 1]);
    return name.replace(/MessageChunk$|Message$/, "").toLowerCase();
  }
  return undefined;
}

export function toMessage(raw: unknown): Message {
  if (!isObj(raw)) return { role: "user", parts: toParts(raw) };
  const type = langchainType(raw);
  const message = raw.lc === 1 && isObj(raw.kwargs) ? raw.kwargs : raw;
  const role =
    (type && LANGCHAIN_ROLES[type]) ??
    (raw.role === "model" ? "assistant" : (message.role ?? raw.role ?? type ?? "user"));
  const toolCallId = message.tool_call_id ?? message.toolCallId;
  const parts =
    role === "tool" && toolCallId !== undefined && !Array.isArray(message.content)
      ? [{ type: "tool_call_response", id: toolCallId, response: message.content }]
      : toParts(message.content ?? message.parts);
  for (const call of message.tool_calls ?? message.toolCalls ?? []) {
    const fn = isObj(call.function) ? call.function : call;
    parts.push({
      type: "tool_call",
      id: call.id ?? call.toolCallId,
      name: fn.name ?? call.toolName,
      arguments: parseArguments(fn.arguments ?? call.args ?? call.input),
    });
  }
  return { role, parts };
}

/** Convert chat messages, moving system messages into system instructions. */
export function splitMessages(messages: unknown): {
  input?: Message[];
  system?: Part[];
} {
  if (!Array.isArray(messages)) return {};
  const input: Message[] = [];
  const system: Part[] = [];
  for (const raw of messages) {
    const message = toMessage(raw);
    if (message.role === "system") system.push(...message.parts);
    else input.push(message);
  }
  return { input, system: system.length ? system : undefined };
}

export function systemInstructions(system: unknown): Part[] | undefined {
  if (system === undefined || system === null || system === "") return undefined;
  if (isObj(system) && "parts" in system) return toParts(system.parts);
  return toParts(system);
}

function toolDefinition(tool: unknown): unknown {
  if (!isObj(tool)) return jsonSafe(tool);
  const fn = isObj(tool.function) ? tool.function : tool;
  if (typeof fn.name !== "string") return jsonSafe(tool);
  return compact({
    type: "function",
    name: fn.name,
    description: fn.description,
    parameters: jsonSafe(
      fn.parameters ?? fn.input_schema ?? fn.inputSchema ?? fn.params_json_schema,
    ),
  });
}

export function toolDefinitions(tools: unknown): unknown[] | undefined {
  if (isObj(tools)) tools = Object.entries(tools).map(([name, tool]) => ({ name, ...tool }));
  if (!Array.isArray(tools) || tools.length === 0) return undefined;
  const out: unknown[] = [];
  for (const tool of tools) {
    if (isObj(tool) && Array.isArray(tool.functionDeclarations))
      out.push(...tool.functionDeclarations.map(toolDefinition));
    else out.push(toolDefinition(tool));
  }
  return out;
}

export function outputMessages(content: unknown, finishReason?: unknown): Message[] {
  const message: Message = { role: "assistant", parts: toParts(content) };
  if (finishReason !== undefined && finishReason !== null)
    message.finish_reason = String(finishReason);
  return [message];
}

const num = (...values: unknown[]): number | undefined => {
  for (const value of values) if (typeof value === "number") return value;
  return undefined;
};

/** Map provider usage objects onto `gen_ai.usage.*` keys. */
export function usageAttributes(usage: unknown): Obj {
  if (!isObj(usage)) return {};
  const input = isObj(usage.input_token_details) ? usage.input_token_details : {};
  const output = isObj(usage.output_token_details) ? usage.output_token_details : {};
  const prompt = isObj(usage.prompt_tokens_details) ? usage.prompt_tokens_details : {};
  const completion = isObj(usage.completion_tokens_details) ? usage.completion_tokens_details : {};
  return compact({
    "gen_ai.usage.input_tokens": num(
      usage.input_tokens,
      usage.inputTokens,
      usage.prompt_tokens,
      usage.promptTokens,
      usage.promptTokenCount,
    ),
    "gen_ai.usage.output_tokens": num(
      usage.output_tokens,
      usage.outputTokens,
      usage.completion_tokens,
      usage.completionTokens,
      usage.candidatesTokenCount,
    ),
    "gen_ai.usage.cache_read.input_tokens": num(
      usage.cache_read_input_tokens,
      usage.cachedInputTokens,
      usage.cachedContentTokenCount,
      input.cache_read,
      prompt.cached_tokens,
    ),
    "gen_ai.usage.cache_creation.input_tokens": num(
      usage.cache_creation_input_tokens,
      input.cache_creation,
    ),
    "gen_ai.usage.reasoning.output_tokens": num(
      usage.reasoningTokens,
      usage.thoughtsTokenCount,
      output.reasoning,
      completion.reasoning_tokens,
    ),
  });
}

function flattenBatches(messages: unknown): unknown[] {
  if (!Array.isArray(messages)) return [];
  return messages.flatMap((batch) => (Array.isArray(batch) ? batch : [batch]));
}

/** Request attributes for a LangChain chat model call. */
export function langchainChatInput(messages: unknown, extraParams?: Obj): Obj {
  const { input, system } = splitMessages(flattenBatches(messages));
  const invocation = isObj(extraParams?.invocation_params) ? extraParams.invocation_params : {};
  return compact({
    "gen_ai.input.messages": input,
    "gen_ai.system_instructions": system,
    "gen_ai.tool.definitions": toolDefinitions(invocation.tools),
  });
}

/** Output messages, finish reasons, model and usage from a LangChain `LLMResult`. */
export function langchainOutput(output: unknown): Obj {
  if (!isObj(output)) return {};
  const messages: Message[] = [];
  const reasons: string[] = [];
  let usage: Obj = {};
  let model: unknown;
  for (const generation of flattenBatches(output.generations)) {
    if (!isObj(generation)) continue;
    const info = isObj(generation.generationInfo) ? generation.generationInfo : {};
    const raw = isObj(generation.message) ? generation.message : undefined;
    const message = raw ? toMessage(raw) : { role: "assistant", parts: toParts(generation.text) };
    message.role = "assistant";
    const source = raw && raw.lc === 1 && isObj(raw.kwargs) ? raw.kwargs : (raw ?? {});
    const meta = isObj(source.response_metadata) ? source.response_metadata : {};
    const reason = info.finish_reason ?? info.stop_reason ?? meta.finish_reason ?? meta.stop_reason;
    if (reason !== undefined && reason !== null) {
      message.finish_reason = String(reason);
      reasons.push(String(reason));
    }
    model ??= meta.model_name ?? meta.model;
    for (const [key, value] of Object.entries(usageAttributes(source.usage_metadata)))
      usage[key] = (usage[key] ?? 0) + value;
    messages.push(message);
  }
  const llmOutput = isObj(output.llmOutput) ? output.llmOutput : {};
  if (Object.keys(usage).length === 0)
    usage = usageAttributes(
      llmOutput.tokenUsage ?? llmOutput.usage ?? llmOutput.estimatedTokenUsage,
    );
  return compact({
    "gen_ai.response.model": model ?? llmOutput.model_name ?? llmOutput.model,
    "gen_ai.response.finish_reasons": reasons.length ? reasons : undefined,
    "gen_ai.output.messages": messages,
    ...usage,
  });
}

/** Tool result attributes; unwraps a LangChain `ToolMessage`. */
export function toolResult(output: unknown): Obj {
  if (isObj(output)) {
    const source = output.lc === 1 && isObj(output.kwargs) ? output.kwargs : output;
    if (source.tool_call_id !== undefined)
      return compact({
        "gen_ai.tool.call.id": source.tool_call_id,
        "gen_ai.tool.call.result": jsonSafe(source.content),
      });
  }
  return { "gen_ai.tool.call.result": jsonSafe(output) };
}
