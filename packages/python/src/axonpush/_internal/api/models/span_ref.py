from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SpanRef")


@_attrs_define
class SpanRef:
    """
    Attributes:
        trace_id (str):
        span_id (str | Unset):
    """

    trace_id: str
    span_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        trace_id = self.trace_id

        span_id = self.span_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "traceId": trace_id,
            }
        )
        if span_id is not UNSET:
            field_dict["spanId"] = span_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trace_id = d.pop("traceId")

        span_id = d.pop("spanId", UNSET)

        span_ref = cls(
            trace_id=trace_id,
            span_id=span_id,
        )

        return span_ref
