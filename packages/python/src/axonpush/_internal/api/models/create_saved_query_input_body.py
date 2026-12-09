from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSavedQueryInputBody")


@_attrs_define
class CreateSavedQueryInputBody:
    """
    Attributes:
        name (str):
        sql (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        shared (bool | Unset):
    """

    name: str
    sql: str
    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    shared: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sql = self.sql

        schema = self.schema

        description = self.description

        shared = self.shared

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "sql": sql,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if shared is not UNSET:
            field_dict["shared"] = shared

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        sql = d.pop("sql")

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        shared = d.pop("shared", UNSET)

        create_saved_query_input_body = cls(
            name=name,
            sql=sql,
            schema=schema,
            description=description,
            shared=shared,
        )

        return create_saved_query_input_body
