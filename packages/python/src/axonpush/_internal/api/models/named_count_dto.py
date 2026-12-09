from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NamedCountDTO")


@_attrs_define
class NamedCountDTO:
    """
    Attributes:
        name (str):
        runs (int):
    """

    name: str
    runs: int

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        runs = self.runs

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "runs": runs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        runs = d.pop("runs")

        named_count_dto = cls(
            name=name,
            runs=runs,
        )

        return named_count_dto
