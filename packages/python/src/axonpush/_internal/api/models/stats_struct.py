from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StatsStruct")


@_attrs_define
class StatsStruct:
    """
    Attributes:
        elapsed_ms (int):
        truncated (bool):
    """

    elapsed_ms: int
    truncated: bool

    def to_dict(self) -> dict[str, Any]:
        elapsed_ms = self.elapsed_ms

        truncated = self.truncated

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "elapsedMs": elapsed_ms,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        elapsed_ms = d.pop("elapsedMs")

        truncated = d.pop("truncated")

        stats_struct = cls(
            elapsed_ms=elapsed_ms,
            truncated=truncated,
        )

        return stats_struct
