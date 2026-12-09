from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage


T = TypeVar("T", bound="EvaluationResult")


@_attrs_define
class EvaluationResult:
    """
    Attributes:
        input_tokens (int):
        latency_ms (float):
        output_tokens (int):
        skipped (bool):
        data_type (str | Unset):
        label (str | Unset):
        prompt (list[ChatMessage] | None | Unset):
        reasoning (str | Unset):
        value (float | Unset):
    """

    input_tokens: int
    latency_ms: float
    output_tokens: int
    skipped: bool
    data_type: str | Unset = UNSET
    label: str | Unset = UNSET
    prompt: list[ChatMessage] | None | Unset = UNSET
    reasoning: str | Unset = UNSET
    value: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage

        input_tokens = self.input_tokens

        latency_ms = self.latency_ms

        output_tokens = self.output_tokens

        skipped = self.skipped

        data_type = self.data_type

        label = self.label

        prompt: list[dict[str, Any]] | None | Unset
        if isinstance(self.prompt, Unset):
            prompt = UNSET
        elif isinstance(self.prompt, list):
            prompt = []
            for prompt_type_0_item_data in self.prompt:
                prompt_type_0_item = prompt_type_0_item_data.to_dict()
                prompt.append(prompt_type_0_item)

        else:
            prompt = self.prompt

        reasoning = self.reasoning

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "inputTokens": input_tokens,
                "latencyMs": latency_ms,
                "outputTokens": output_tokens,
                "skipped": skipped,
            }
        )
        if data_type is not UNSET:
            field_dict["dataType"] = data_type
        if label is not UNSET:
            field_dict["label"] = label
        if prompt is not UNSET:
            field_dict["prompt"] = prompt
        if reasoning is not UNSET:
            field_dict["reasoning"] = reasoning
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_message import ChatMessage

        d = dict(src_dict)
        input_tokens = d.pop("inputTokens")

        latency_ms = d.pop("latencyMs")

        output_tokens = d.pop("outputTokens")

        skipped = d.pop("skipped")

        data_type = d.pop("dataType", UNSET)

        label = d.pop("label", UNSET)

        def _parse_prompt(data: object) -> list[ChatMessage] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prompt_type_0 = []
                _prompt_type_0 = data
                for prompt_type_0_item_data in _prompt_type_0:
                    prompt_type_0_item = ChatMessage.from_dict(prompt_type_0_item_data)

                    prompt_type_0.append(prompt_type_0_item)

                return prompt_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChatMessage] | None | Unset, data)

        prompt = _parse_prompt(d.pop("prompt", UNSET))

        reasoning = d.pop("reasoning", UNSET)

        value = d.pop("value", UNSET)

        evaluation_result = cls(
            input_tokens=input_tokens,
            latency_ms=latency_ms,
            output_tokens=output_tokens,
            skipped=skipped,
            data_type=data_type,
            label=label,
            prompt=prompt,
            reasoning=reasoning,
            value=value,
        )

        return evaluation_result
