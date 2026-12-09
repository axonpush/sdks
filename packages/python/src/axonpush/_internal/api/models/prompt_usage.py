from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PromptUsage")


@_attrs_define
class PromptUsage:
    """
    Attributes:
        avg_duration_ms (float):
        cost_usd (float):
        errors (int):
        input_tokens (int):
        last_seen_at (str):
        output_tokens (int):
        spans (int):
        version (str): The span's gen_ai.prompt.version; empty when spans did not record one
    """

    avg_duration_ms: float
    cost_usd: float
    errors: int
    input_tokens: int
    last_seen_at: str
    output_tokens: int
    spans: int
    version: str

    def to_dict(self) -> dict[str, Any]:
        avg_duration_ms = self.avg_duration_ms

        cost_usd = self.cost_usd

        errors = self.errors

        input_tokens = self.input_tokens

        last_seen_at = self.last_seen_at

        output_tokens = self.output_tokens

        spans = self.spans

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "avgDurationMs": avg_duration_ms,
                "costUsd": cost_usd,
                "errors": errors,
                "inputTokens": input_tokens,
                "lastSeenAt": last_seen_at,
                "outputTokens": output_tokens,
                "spans": spans,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        avg_duration_ms = d.pop("avgDurationMs")

        cost_usd = d.pop("costUsd")

        errors = d.pop("errors")

        input_tokens = d.pop("inputTokens")

        last_seen_at = d.pop("lastSeenAt")

        output_tokens = d.pop("outputTokens")

        spans = d.pop("spans")

        version = d.pop("version")

        prompt_usage = cls(
            avg_duration_ms=avg_duration_ms,
            cost_usd=cost_usd,
            errors=errors,
            input_tokens=input_tokens,
            last_seen_at=last_seen_at,
            output_tokens=output_tokens,
            spans=spans,
            version=version,
        )

        return prompt_usage
