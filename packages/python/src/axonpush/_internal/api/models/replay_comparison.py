from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReplayComparison")


@_attrs_define
class ReplayComparison:
    """
    Attributes:
        finish_changed (bool):
        input_token_delta (int):
        latency_delta_ms (float):
        output_token_delta (int):
        text_changed (bool):
        tool_calls_changed (bool):
    """

    finish_changed: bool
    input_token_delta: int
    latency_delta_ms: float
    output_token_delta: int
    text_changed: bool
    tool_calls_changed: bool

    def to_dict(self) -> dict[str, Any]:
        finish_changed = self.finish_changed

        input_token_delta = self.input_token_delta

        latency_delta_ms = self.latency_delta_ms

        output_token_delta = self.output_token_delta

        text_changed = self.text_changed

        tool_calls_changed = self.tool_calls_changed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "finishChanged": finish_changed,
                "inputTokenDelta": input_token_delta,
                "latencyDeltaMs": latency_delta_ms,
                "outputTokenDelta": output_token_delta,
                "textChanged": text_changed,
                "toolCallsChanged": tool_calls_changed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        finish_changed = d.pop("finishChanged")

        input_token_delta = d.pop("inputTokenDelta")

        latency_delta_ms = d.pop("latencyDeltaMs")

        output_token_delta = d.pop("outputTokenDelta")

        text_changed = d.pop("textChanged")

        tool_calls_changed = d.pop("toolCallsChanged")

        replay_comparison = cls(
            finish_changed=finish_changed,
            input_token_delta=input_token_delta,
            latency_delta_ms=latency_delta_ms,
            output_token_delta=output_token_delta,
            text_changed=text_changed,
            tool_calls_changed=tool_calls_changed,
        )

        return replay_comparison
