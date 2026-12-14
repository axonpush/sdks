from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FailureReason")


@_attrs_define
class FailureReason:
    """
    Attributes:
        count (int):
        fingerprint (str):
        new (bool): First seen during this period
        title (str):
        sample_trace_id (str | Unset):
    """

    count: int
    fingerprint: str
    new: bool
    title: str
    sample_trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        fingerprint = self.fingerprint

        new = self.new

        title = self.title

        sample_trace_id = self.sample_trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "fingerprint": fingerprint,
                "new": new,
                "title": title,
            }
        )
        if sample_trace_id is not UNSET:
            field_dict["sampleTraceId"] = sample_trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        fingerprint = d.pop("fingerprint")

        new = d.pop("new")

        title = d.pop("title")

        sample_trace_id = d.pop("sampleTraceId", UNSET)

        failure_reason = cls(
            count=count,
            fingerprint=fingerprint,
            new=new,
            title=title,
            sample_trace_id=sample_trace_id,
        )

        return failure_reason
