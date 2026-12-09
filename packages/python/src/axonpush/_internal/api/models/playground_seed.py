from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage
    from ..models.chat_tool import ChatTool
    from ..models.model_params import ModelParams
    from ..models.prompt_ref import PromptRef


T = TypeVar("T", bound="PlaygroundSeed")


@_attrs_define
class PlaygroundSeed:
    """
    Attributes:
        messages (list[ChatMessage] | None):
        params (ModelParams):
        span_id (str):
        tools (list[ChatTool] | None):
        trace_id (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        latency_ms (float | Unset):
        model (str | Unset):
        output (str | Unset): What the span answered, to compare re-runs against
        prompt (PromptRef | Unset):
        provider (str | Unset):
    """

    messages: list[ChatMessage] | None
    params: ModelParams
    span_id: str
    tools: list[ChatTool] | None
    trace_id: str
    schema: str | Unset = UNSET
    latency_ms: float | Unset = UNSET
    model: str | Unset = UNSET
    output: str | Unset = UNSET
    prompt: PromptRef | Unset = UNSET
    provider: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage
        from ..models.chat_tool import ChatTool
        from ..models.model_params import ModelParams
        from ..models.prompt_ref import PromptRef

        messages: list[dict[str, Any]] | None
        if isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)

        else:
            messages = self.messages

        params = self.params.to_dict()

        span_id = self.span_id

        tools: list[dict[str, Any]] | None
        if isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)

        else:
            tools = self.tools

        trace_id = self.trace_id

        schema = self.schema

        latency_ms = self.latency_ms

        model = self.model

        output = self.output

        prompt: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prompt, Unset):
            prompt = self.prompt.to_dict()

        provider = self.provider

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "messages": messages,
                "params": params,
                "spanId": span_id,
                "tools": tools,
                "traceId": trace_id,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if latency_ms is not UNSET:
            field_dict["latencyMs"] = latency_ms
        if model is not UNSET:
            field_dict["model"] = model
        if output is not UNSET:
            field_dict["output"] = output
        if prompt is not UNSET:
            field_dict["prompt"] = prompt
        if provider is not UNSET:
            field_dict["provider"] = provider

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_message import ChatMessage
        from ..models.chat_tool import ChatTool
        from ..models.model_params import ModelParams
        from ..models.prompt_ref import PromptRef

        d = dict(src_dict)

        def _parse_messages(data: object) -> list[ChatMessage] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                messages_type_0 = []
                _messages_type_0 = data
                for messages_type_0_item_data in _messages_type_0:
                    messages_type_0_item = ChatMessage.from_dict(
                        messages_type_0_item_data
                    )

                    messages_type_0.append(messages_type_0_item)

                return messages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChatMessage] | None, data)

        messages = _parse_messages(d.pop("messages"))

        params = ModelParams.from_dict(d.pop("params"))

        span_id = d.pop("spanId")

        def _parse_tools(data: object) -> list[ChatTool] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in _tools_type_0:
                    tools_type_0_item = ChatTool.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChatTool] | None, data)

        tools = _parse_tools(d.pop("tools"))

        trace_id = d.pop("traceId")

        schema = d.pop("$schema", UNSET)

        latency_ms = d.pop("latencyMs", UNSET)

        model = d.pop("model", UNSET)

        output = d.pop("output", UNSET)

        _prompt = d.pop("prompt", UNSET)
        prompt: PromptRef | Unset
        if isinstance(_prompt, Unset):
            prompt = UNSET
        else:
            prompt = PromptRef.from_dict(_prompt)

        provider = d.pop("provider", UNSET)

        playground_seed = cls(
            messages=messages,
            params=params,
            span_id=span_id,
            tools=tools,
            trace_id=trace_id,
            schema=schema,
            latency_ms=latency_ms,
            model=model,
            output=output,
            prompt=prompt,
            provider=provider,
        )

        return playground_seed
