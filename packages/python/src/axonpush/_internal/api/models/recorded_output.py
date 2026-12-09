from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.replay_message import ReplayMessage


T = TypeVar("T", bound="RecordedOutput")


@_attrs_define
class RecordedOutput:
    """
    Attributes:
        duration_ms (float | Unset):
        finish_reason (str | Unset):
        input_tokens (int | Unset):
        message (ReplayMessage | Unset):
        model (str | Unset):
        output_tokens (int | Unset):
    """

    duration_ms: float | Unset = UNSET
    finish_reason: str | Unset = UNSET
    input_tokens: int | Unset = UNSET
    message: ReplayMessage | Unset = UNSET
    model: str | Unset = UNSET
    output_tokens: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.replay_message import ReplayMessage

        duration_ms = self.duration_ms

        finish_reason = self.finish_reason

        input_tokens = self.input_tokens

        message: dict[str, Any] | Unset = UNSET
        if not isinstance(self.message, Unset):
            message = self.message.to_dict()

        model = self.model

        output_tokens = self.output_tokens

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms
        if finish_reason is not UNSET:
            field_dict["finishReason"] = finish_reason
        if input_tokens is not UNSET:
            field_dict["inputTokens"] = input_tokens
        if message is not UNSET:
            field_dict["message"] = message
        if model is not UNSET:
            field_dict["model"] = model
        if output_tokens is not UNSET:
            field_dict["outputTokens"] = output_tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.replay_message import ReplayMessage

        d = dict(src_dict)
        duration_ms = d.pop("durationMs", UNSET)

        finish_reason = d.pop("finishReason", UNSET)

        input_tokens = d.pop("inputTokens", UNSET)

        _message = d.pop("message", UNSET)
        message: ReplayMessage | Unset
        if isinstance(_message, Unset):
            message = UNSET
        else:
            message = ReplayMessage.from_dict(_message)

        model = d.pop("model", UNSET)

        output_tokens = d.pop("outputTokens", UNSET)

        recorded_output = cls(
            duration_ms=duration_ms,
            finish_reason=finish_reason,
            input_tokens=input_tokens,
            message=message,
            model=model,
            output_tokens=output_tokens,
        )

        return recorded_output
