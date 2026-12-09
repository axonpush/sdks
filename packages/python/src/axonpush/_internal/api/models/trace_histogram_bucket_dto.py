from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceHistogramBucketDTO")


@_attrs_define
class TraceHistogramBucketDTO:
    """
    Attributes:
        failed (int):
        ok (int):
        rejected (int):
        start (str):
    """

    failed: int
    ok: int
    rejected: int
    start: str

    def to_dict(self) -> dict[str, Any]:
        failed = self.failed

        ok = self.ok

        rejected = self.rejected

        start = self.start

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "failed": failed,
                "ok": ok,
                "rejected": rejected,
                "start": start,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        failed = d.pop("failed")

        ok = d.pop("ok")

        rejected = d.pop("rejected")

        start = d.pop("start")

        trace_histogram_bucket_dto = cls(
            failed=failed,
            ok=ok,
            rejected=rejected,
            start=start,
        )

        return trace_histogram_bucket_dto
