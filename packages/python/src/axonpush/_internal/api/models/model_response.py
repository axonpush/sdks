from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_tool_call import ChatToolCall


T = TypeVar("T", bound="ModelResponse")


@_attrs_define
class ModelResponse:
    """
    Attributes:
        content (str):
        input_tokens (int):
        latency_ms (float):
        model (str):
        output_tokens (int):
        cache_read_tokens (int | Unset):
        cache_write_tokens (int | Unset):
        finish_reason (str | Unset):
        tool_calls (list[ChatToolCall] | None | Unset):
    """

    content: str
    input_tokens: int
    latency_ms: float
    model: str
    output_tokens: int
    cache_read_tokens: int | Unset = UNSET
    cache_write_tokens: int | Unset = UNSET
    finish_reason: str | Unset = UNSET
    tool_calls: list[ChatToolCall] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_tool_call import ChatToolCall

        content = self.content

        input_tokens = self.input_tokens

        latency_ms = self.latency_ms

        model = self.model

        output_tokens = self.output_tokens

        cache_read_tokens = self.cache_read_tokens

        cache_write_tokens = self.cache_write_tokens

        finish_reason = self.finish_reason

        tool_calls: list[dict[str, Any]] | None | Unset
        if isinstance(self.tool_calls, Unset):
            tool_calls = UNSET
        elif isinstance(self.tool_calls, list):
            tool_calls = []
            for tool_calls_type_0_item_data in self.tool_calls:
                tool_calls_type_0_item = tool_calls_type_0_item_data.to_dict()
                tool_calls.append(tool_calls_type_0_item)

        else:
            tool_calls = self.tool_calls

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
                "inputTokens": input_tokens,
                "latencyMs": latency_ms,
                "model": model,
                "outputTokens": output_tokens,
            }
        )
        if cache_read_tokens is not UNSET:
            field_dict["cacheReadTokens"] = cache_read_tokens
        if cache_write_tokens is not UNSET:
            field_dict["cacheWriteTokens"] = cache_write_tokens
        if finish_reason is not UNSET:
            field_dict["finishReason"] = finish_reason
        if tool_calls is not UNSET:
            field_dict["toolCalls"] = tool_calls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_tool_call import ChatToolCall

        d = dict(src_dict)
        content = d.pop("content")

        input_tokens = d.pop("inputTokens")

        latency_ms = d.pop("latencyMs")

        model = d.pop("model")

        output_tokens = d.pop("outputTokens")

        cache_read_tokens = d.pop("cacheReadTokens", UNSET)

        cache_write_tokens = d.pop("cacheWriteTokens", UNSET)

        finish_reason = d.pop("finishReason", UNSET)

        def _parse_tool_calls(data: object) -> list[ChatToolCall] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tool_calls_type_0 = []
                _tool_calls_type_0 = data
                for tool_calls_type_0_item_data in _tool_calls_type_0:
                    tool_calls_type_0_item = ChatToolCall.from_dict(
                        tool_calls_type_0_item_data
                    )

                    tool_calls_type_0.append(tool_calls_type_0_item)

                return tool_calls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChatToolCall] | None | Unset, data)

        tool_calls = _parse_tool_calls(d.pop("toolCalls", UNSET))

        model_response = cls(
            content=content,
            input_tokens=input_tokens,
            latency_ms=latency_ms,
            model=model,
            output_tokens=output_tokens,
            cache_read_tokens=cache_read_tokens,
            cache_write_tokens=cache_write_tokens,
            finish_reason=finish_reason,
            tool_calls=tool_calls,
        )

        return model_response
