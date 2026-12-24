from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ToolWork")


@_attrs_define
class ToolWork:
    """
    Attributes:
        calls (int):
        failed (int):
        rejected (int):
    """

    calls: int
    failed: int
    rejected: int

    def to_dict(self) -> dict[str, Any]:
        calls = self.calls

        failed = self.failed

        rejected = self.rejected

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calls": calls,
                "failed": failed,
                "rejected": rejected,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        calls = d.pop("calls")

        failed = d.pop("failed")

        rejected = d.pop("rejected")

        tool_work = cls(
            calls=calls,
            failed=failed,
            rejected=rejected,
        )

        return tool_work
