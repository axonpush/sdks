from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HandoffEdgeDTO")


@_attrs_define
class HandoffEdgeDTO:
    """
    Attributes:
        count (int):
        failed (int): Handoffs whose receiving span failed
        from_ (str):
        runs (int):
        to (str):
    """

    count: int
    failed: int
    from_: str
    runs: int
    to: str

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        failed = self.failed

        from_ = self.from_

        runs = self.runs

        to = self.to

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "failed": failed,
                "from": from_,
                "runs": runs,
                "to": to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        failed = d.pop("failed")

        from_ = d.pop("from")

        runs = d.pop("runs")

        to = d.pop("to")

        handoff_edge_dto = cls(
            count=count,
            failed=failed,
            from_=from_,
            runs=runs,
            to=to,
        )

        return handoff_edge_dto
