from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ComponentUse")


@_attrs_define
class ComponentUse:
    """
    Attributes:
        uses (int):
        value (str):
    """

    uses: int
    value: str

    def to_dict(self) -> dict[str, Any]:
        uses = self.uses

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uses": uses,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uses = d.pop("uses")

        value = d.pop("value")

        component_use = cls(
            uses=uses,
            value=value,
        )

        return component_use
