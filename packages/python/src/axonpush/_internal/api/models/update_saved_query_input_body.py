from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSavedQueryInputBody")


@_attrs_define
class UpdateSavedQueryInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        name (str | Unset):
        shared (bool | Unset):
        sql (str | Unset):
    """

    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    name: str | Unset = UNSET
    shared: bool | Unset = UNSET
    sql: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        description = self.description

        name = self.name

        shared = self.shared

        sql = self.sql

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if name is not UNSET:
            field_dict["name"] = name
        if shared is not UNSET:
            field_dict["shared"] = shared
        if sql is not UNSET:
            field_dict["sql"] = sql

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        name = d.pop("name", UNSET)

        shared = d.pop("shared", UNSET)

        sql = d.pop("sql", UNSET)

        update_saved_query_input_body = cls(
            schema=schema,
            description=description,
            name=name,
            shared=shared,
            sql=sql,
        )

        return update_saved_query_input_body
