"""Convert framework payloads into OTel GenAI semantic-convention content.

Every value is kept in full. Message shapes follow the GenAI semconv JSON
schema; provider blocks with no semconv equivalent are kept as given.
"""

from __future__ import annotations

import json
from typing import Any, Dict, List, Mapping, Optional

INPUT_MESSAGES = "gen_ai.input.messages"
OUTPUT_MESSAGES = "gen_ai.output.messages"
SYSTEM_INSTRUCTIONS = "gen_ai.system_instructions"
TOOL_DEFINITIONS = "gen_ai.tool.definitions"
TOOL_NAME = "gen_ai.tool.name"
TOOL_CALL_ID = "gen_ai.tool.call.id"
TOOL_CALL_ARGUMENTS = "gen_ai.tool.call.arguments"
TOOL_CALL_RESULT = "gen_ai.tool.call.result"


def plain(value: Any) -> Any:
    """Turn SDK objects into JSON-compatible values without dropping anything."""
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, Mapping):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [plain(v) for v in value]
    for method in ("model_dump", "dict", "to_dict"):
        dump = getattr(value, method, None)
        if callable(dump):
            try:
                return plain(dump())
            except Exception:
                continue
    fields = {k: v for k, v in getattr(value, "__dict__", {}).items() if not k.startswith("_")}
    if fields:
        return {k: plain(v) for k, v in fields.items()}
    return str(value)


def parse_json(value: Any) -> Any:
    """Decode a JSON object or array held in a string; return anything else as is."""
    if isinstance(value, str) and value.strip()[:1] in ("{", "["):
        try:
            return json.loads(value)
        except ValueError:
            return value
    return value


def text_parts(content: Any) -> List[Dict[str, Any]]:
    if content is None or content == "":
        return []
    if isinstance(content, str):
        return [{"type": "text", "content": content}]
    if isinstance(content, list):
        return [_part(block) for block in content]
    return [_part(content)]


def _part(block: Any) -> Dict[str, Any]:
    if isinstance(block, str):
        return {"type": "text", "content": block}
    data = plain(block)
    if not isinstance(data, dict):
        return {"type": "text", "content": str(data)}
    if "type" not in data and isinstance(getattr(block, "type", None), str):
        data = {"type": block.type, **data}
    kind = data.get("type")
    if kind in ("text", "input_text", "output_text") and "text" in data:
        return {"type": "text", "content": data["text"]}
    if kind == "tool_use":
        return {
            "type": "tool_call",
            "id": data.get("id"),
            "name": data.get("name"),
            "arguments": data.get("input"),
        }
    if kind == "tool_result":
        return {
            "type": "tool_call_response",
            "id": data.get("tool_use_id"),
            "response": data.get("content"),
        }
    if kind in ("thinking", "reasoning") and "thinking" in data:
        return {"type": "reasoning", "content": data["thinking"]}
    return data


def _openai_tool_calls(calls: Any) -> List[Dict[str, Any]]:
    parts = []
    for call in plain(calls) or []:
        function = call.get("function") or {}
        parts.append(
            {
                "type": "tool_call",
                "id": call.get("id"),
                "name": function.get("name", call.get("name")),
                "arguments": parse_json(function.get("arguments", call.get("args"))),
            }
        )
    return parts


def message(role: str, content: Any, **extra: Any) -> Dict[str, Any]:
    out: Dict[str, Any] = {"role": role, "parts": text_parts(content)}
    out.update({k: v for k, v in extra.items() if v is not None})
    return out


def chat_messages(messages: Any) -> List[Dict[str, Any]]:
    """Convert Anthropic- or OpenAI-style request messages."""
    out = []
    for raw in plain(messages) or []:
        if not isinstance(raw, dict):
            out.append(message("user", raw))
            continue
        role = str(raw.get("role", "user"))
        if role == "tool":
            out.append(
                {
                    "role": "tool",
                    "parts": [
                        {
                            "type": "tool_call_response",
                            "id": raw.get("tool_call_id"),
                            "response": raw.get("content"),
                        }
                    ],
                }
            )
            continue
        entry = message(role, raw.get("content"))
        entry["parts"].extend(_openai_tool_calls(raw.get("tool_calls")))
        out.append(entry)
    return out


def system_instructions(system: Any) -> Optional[List[Dict[str, Any]]]:
    parts = text_parts(plain(system))
    return parts or None


def tool_definitions(tools: Any) -> Optional[List[Dict[str, Any]]]:
    """Convert Anthropic, OpenAI or LangChain tool schemas."""
    out: List[Dict[str, Any]] = []
    for raw in plain(tools) or []:
        if not isinstance(raw, dict):
            out.append({"type": "function", "name": str(raw)})
            continue
        nested = raw.get("function")
        function: Dict[str, Any] = nested if isinstance(nested, dict) else raw
        if "name" not in function:
            out.append(raw)
            continue
        out.append(
            {
                "type": "function",
                "name": function.get("name"),
                "description": function.get("description"),
                "parameters": function.get("parameters", function.get("input_schema")),
            }
        )
    return out or None


_LC_ROLES = {"human": "user", "ai": "assistant", "system": "system", "tool": "tool"}


def langchain_message(msg: Any) -> Dict[str, Any]:
    kind = str(getattr(msg, "type", "user"))
    role = _LC_ROLES.get(kind, getattr(msg, "role", None) or kind)
    if role == "tool":
        return {
            "role": "tool",
            "parts": [
                {
                    "type": "tool_call_response",
                    "id": getattr(msg, "tool_call_id", None),
                    "response": plain(getattr(msg, "content", None)),
                }
            ],
        }
    entry = message(role, plain(getattr(msg, "content", None)))
    for call in getattr(msg, "tool_calls", None) or []:
        call = plain(call)
        entry["parts"].append(
            {
                "type": "tool_call",
                "id": call.get("id"),
                "name": call.get("name"),
                "arguments": call.get("args"),
            }
        )
    return entry


def langchain_input(messages: Any) -> Dict[str, Any]:
    """Split LangChain chat messages into input messages and system instructions."""
    flat = [m for batch in messages or [] for m in (batch if isinstance(batch, list) else [batch])]
    converted = [langchain_message(m) for m in flat]
    system = [part for m in converted if m["role"] == "system" for part in m["parts"]]
    payload: Dict[str, Any] = {INPUT_MESSAGES: [m for m in converted if m["role"] != "system"]}
    if system:
        payload[SYSTEM_INSTRUCTIONS] = system
    return payload


def langchain_output(response: Any) -> Dict[str, Any]:
    """Output messages, finish reasons, model and usage from an ``LLMResult``."""
    outputs = []
    reasons = []
    usage: Dict[str, Any] = {}
    for batch in getattr(response, "generations", None) or []:
        for gen in batch:
            info = getattr(gen, "generation_info", None) or {}
            msg = getattr(gen, "message", None)
            reason = info.get("finish_reason") or info.get("stop_reason")
            if msg is not None:
                entry = langchain_message(msg)
                entry["role"] = "assistant"
                meta = getattr(msg, "response_metadata", None) or {}
                reason = reason or meta.get("finish_reason") or meta.get("stop_reason")
                usage = _merge_usage(usage, getattr(msg, "usage_metadata", None))
            else:
                entry = message("assistant", getattr(gen, "text", None))
            if reason:
                entry["finish_reason"] = reason
                reasons.append(reason)
            outputs.append(entry)
    payload: Dict[str, Any] = {OUTPUT_MESSAGES: outputs}
    if reasons:
        payload["gen_ai.response.finish_reasons"] = reasons
    llm_output = getattr(response, "llm_output", None) or {}
    model = llm_output.get("model_name") or llm_output.get("model")
    if model:
        payload["gen_ai.response.model"] = model
    if not usage:
        usage = usage_payload(llm_output.get("token_usage") or llm_output.get("usage"))
    payload.update(usage)
    return payload


def _merge_usage(current: Dict[str, Any], usage: Any) -> Dict[str, Any]:
    merged = dict(current)
    for key, value in usage_payload(usage).items():
        merged[key] = merged.get(key, 0) + value
    return merged


def usage_payload(usage: Any) -> Dict[str, Any]:
    """Map Anthropic, OpenAI or LangChain usage onto ``gen_ai.usage.*``."""
    data = plain(usage)
    if not isinstance(data, dict):
        return {}
    input_details = data.get("input_token_details") or data.get("prompt_tokens_details") or {}
    output_details = data.get("output_token_details") or data.get("completion_tokens_details") or {}
    values = {
        "gen_ai.usage.input_tokens": _first(data, "input_tokens", "prompt_tokens"),
        "gen_ai.usage.output_tokens": _first(data, "output_tokens", "completion_tokens"),
        "gen_ai.usage.cache_read.input_tokens": _first(data, "cache_read_input_tokens")
        or _first(input_details, "cache_read", "cached_tokens"),
        "gen_ai.usage.cache_creation.input_tokens": _first(data, "cache_creation_input_tokens")
        or _first(input_details, "cache_creation"),
        "gen_ai.usage.reasoning.output_tokens": _first(
            output_details, "reasoning", "reasoning_tokens"
        ),
    }
    return {k: v for k, v in values.items() if isinstance(v, int)}


def _first(data: Any, *keys: str) -> Any:
    if not isinstance(data, dict):
        return None
    for key in keys:
        if data.get(key) is not None:
            return data[key]
    return None


def langchain_tool_start(tool_name: str, input_str: str, kwargs: Dict[str, Any]) -> Dict[str, Any]:
    inputs = kwargs.get("inputs")
    payload: Dict[str, Any] = {
        "tool_name": tool_name,
        TOOL_NAME: tool_name,
        TOOL_CALL_ARGUMENTS: plain(inputs) if inputs is not None else parse_json(input_str),
    }
    if kwargs.get("tool_call_id"):
        payload[TOOL_CALL_ID] = kwargs["tool_call_id"]
    return payload


def langchain_tool_end(output: Any) -> Dict[str, Any]:
    payload: Dict[str, Any] = {}
    call_id = getattr(output, "tool_call_id", None)
    if call_id:
        payload[TOOL_CALL_ID] = call_id
        output = getattr(output, "content", output)
    payload[TOOL_CALL_RESULT] = plain(output)
    return payload


def langchain_request(model: str, kwargs: Dict[str, Any], operation: str) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        "gen_ai.operation.name": operation,
        "gen_ai.request.model": model,
    }
    provider = (kwargs.get("metadata") or {}).get("ls_provider")
    if provider:
        payload["gen_ai.provider.name"] = provider
    tools = tool_definitions((kwargs.get("invocation_params") or {}).get("tools"))
    if tools:
        payload[TOOL_DEFINITIONS] = tools
    return payload


def responses_items(items: Any) -> List[Dict[str, Any]]:
    """Convert OpenAI Responses API input or output items into semconv messages."""
    out: List[Dict[str, Any]] = []
    for raw in plain(items) or []:
        if not isinstance(raw, dict):
            out.append(message("user", raw))
            continue
        kind = raw.get("type")
        if kind == "function_call":
            out.append(
                {
                    "role": "assistant",
                    "parts": [
                        {
                            "type": "tool_call",
                            "id": raw.get("call_id"),
                            "name": raw.get("name"),
                            "arguments": parse_json(raw.get("arguments")),
                        }
                    ],
                }
            )
        elif kind == "function_call_output":
            out.append(
                {
                    "role": "tool",
                    "parts": [
                        {
                            "type": "tool_call_response",
                            "id": raw.get("call_id"),
                            "response": raw.get("output"),
                        }
                    ],
                }
            )
        elif "role" in raw:
            out.append(message(str(raw["role"]), raw.get("content")))
        else:
            out.append({"role": "assistant", "parts": [raw]})
    return out
