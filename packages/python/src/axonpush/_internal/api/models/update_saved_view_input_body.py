from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSavedViewInputBody")


@_attrs_define
class UpdateSavedViewInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        name (str | Unset):
        query (str | Unset):
        shared (bool | Unset):
    """

    schema: str | Unset = UNSET
    name: str | Unset = UNSET
    query: str | Unset = UNSET
    shared: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        name = self.name

        query = self.query

        shared = self.shared

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if name is not UNSET:
            field_dict["name"] = name
        if query is not UNSET:
            field_dict["query"] = query
        if shared is not UNSET:
            field_dict["shared"] = shared

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        name = d.pop("name", UNSET)

        query = d.pop("query", UNSET)

        shared = d.pop("shared", UNSET)

        update_saved_view_input_body = cls(
            schema=schema,
            name=name,
            query=query,
            shared=shared,
        )

        return update_saved_view_input_body
