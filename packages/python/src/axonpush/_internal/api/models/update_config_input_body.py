from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateConfigInputBody")


@_attrs_define
class UpdateConfigInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        archived (bool | Unset):
        description (str | Unset):
    """

    schema: str | Unset = UNSET
    archived: bool | Unset = UNSET
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        archived = self.archived

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if archived is not UNSET:
            field_dict["archived"] = archived
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        archived = d.pop("archived", UNSET)

        description = d.pop("description", UNSET)

        update_config_input_body = cls(
            schema=schema,
            archived=archived,
            description=description,
        )

        return update_config_input_body
