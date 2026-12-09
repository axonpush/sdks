from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InsightCountsDTO")


@_attrs_define
class InsightCountsDTO:
    """
    Attributes:
        acknowledged (int):
        ignored (int):
        open_ (int):
        resolved (int):
    """

    acknowledged: int
    ignored: int
    open_: int
    resolved: int

    def to_dict(self) -> dict[str, Any]:
        acknowledged = self.acknowledged

        ignored = self.ignored

        open_ = self.open_

        resolved = self.resolved

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "acknowledged": acknowledged,
                "ignored": ignored,
                "open": open_,
                "resolved": resolved,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        acknowledged = d.pop("acknowledged")

        ignored = d.pop("ignored")

        open_ = d.pop("open")

        resolved = d.pop("resolved")

        insight_counts_dto = cls(
            acknowledged=acknowledged,
            ignored=ignored,
            open_=open_,
            resolved=resolved,
        )

        return insight_counts_dto
