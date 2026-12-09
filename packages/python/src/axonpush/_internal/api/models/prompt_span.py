from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PromptSpan")


@_attrs_define
class PromptSpan:
    """
    Attributes:
        model (str):
        name (str):
        occurred_at (str):
        span_id (str):
        status (str):
        trace_id (str):
        version (str):
        duration_ms (float | Unset):
    """

    model: str
    name: str
    occurred_at: str
    span_id: str
    status: str
    trace_id: str
    version: str
    duration_ms: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        name = self.name

        occurred_at = self.occurred_at

        span_id = self.span_id

        status = self.status

        trace_id = self.trace_id

        version = self.version

        duration_ms = self.duration_ms

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "model": model,
                "name": name,
                "occurredAt": occurred_at,
                "spanId": span_id,
                "status": status,
                "traceId": trace_id,
                "version": version,
            }
        )
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        model = d.pop("model")

        name = d.pop("name")

        occurred_at = d.pop("occurredAt")

        span_id = d.pop("spanId")

        status = d.pop("status")

        trace_id = d.pop("traceId")

        version = d.pop("version")

        duration_ms = d.pop("durationMs", UNSET)

        prompt_span = cls(
            model=model,
            name=name,
            occurred_at=occurred_at,
            span_id=span_id,
            status=status,
            trace_id=trace_id,
            version=version,
            duration_ms=duration_ms,
        )

        return prompt_span
