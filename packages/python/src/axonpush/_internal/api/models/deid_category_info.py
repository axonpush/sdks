from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeidCategoryInfo")


@_attrs_define
class DeidCategoryInfo:
    """
    Attributes:
        default_action (str):
        description (str):
        id (str):
        label (str):
    """

    default_action: str
    description: str
    id: str
    label: str

    def to_dict(self) -> dict[str, Any]:
        default_action = self.default_action

        description = self.description

        id = self.id

        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "defaultAction": default_action,
                "description": description,
                "id": id,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        default_action = d.pop("defaultAction")

        description = d.pop("description")

        id = d.pop("id")

        label = d.pop("label")

        deid_category_info = cls(
            default_action=default_action,
            description=description,
            id=id,
            label=label,
        )

        return deid_category_info
