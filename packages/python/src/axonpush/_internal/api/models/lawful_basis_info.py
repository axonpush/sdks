from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LawfulBasisInfo")


@_attrs_define
class LawfulBasisInfo:
    """
    Attributes:
        description (str):
        id (str):
        label (str):
    """

    description: str
    id: str
    label: str

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        id = self.id

        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "id": id,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        id = d.pop("id")

        label = d.pop("label")

        lawful_basis_info = cls(
            description=description,
            id=id,
            label=label,
        )

        return lawful_basis_info
