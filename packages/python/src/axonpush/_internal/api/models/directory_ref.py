from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.directory_ref_type import DirectoryRefType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectoryRef")


@_attrs_define
class DirectoryRef:
    """
    Attributes:
        id (str):
        type_ (DirectoryRefType):
    """

    id: str
    type_: DirectoryRefType

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = DirectoryRefType(d.pop("type"))

        directory_ref = cls(
            id=id,
            type_=type_,
        )

        return directory_ref
