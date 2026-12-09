from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.replay_message import ReplayMessage
    from ..models.replay_usage import ReplayUsage


T = TypeVar("T", bound="ReplayCompletion")


@_attrs_define
class ReplayCompletion:
    """
    Attributes:
        latency_ms (float):
        message (ReplayMessage):
        usage (ReplayUsage):
        finish_reason (str | Unset):
        model (str | Unset):
    """

    latency_ms: float
    message: ReplayMessage
    usage: ReplayUsage
    finish_reason: str | Unset = UNSET
    model: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.replay_message import ReplayMessage
        from ..models.replay_usage import ReplayUsage

        latency_ms = self.latency_ms

        message = self.message.to_dict()

        usage = self.usage.to_dict()

        finish_reason = self.finish_reason

        model = self.model

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "latencyMs": latency_ms,
                "message": message,
                "usage": usage,
            }
        )
        if finish_reason is not UNSET:
            field_dict["finishReason"] = finish_reason
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.replay_message import ReplayMessage
        from ..models.replay_usage import ReplayUsage

        d = dict(src_dict)
        latency_ms = d.pop("latencyMs")

        message = ReplayMessage.from_dict(d.pop("message"))

        usage = ReplayUsage.from_dict(d.pop("usage"))

        finish_reason = d.pop("finishReason", UNSET)

        model = d.pop("model", UNSET)

        replay_completion = cls(
            latency_ms=latency_ms,
            message=message,
            usage=usage,
            finish_reason=finish_reason,
            model=model,
        )

        return replay_completion
