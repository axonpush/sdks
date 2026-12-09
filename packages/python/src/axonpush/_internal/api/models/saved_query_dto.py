from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SavedQueryDTO")


@_attrs_define
class SavedQueryDTO:
    """
    Attributes:
        created_at (str):
        created_by (str):
        description (str):
        id (str):
        mine (bool): The caller wrote it and may change or delete it
        name (str):
        shared (bool): Visible to everyone in the organisation
        sql (str):
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    created_at: str
    created_by: str
    description: str
    id: str
    mine: bool
    name: str
    shared: bool
    sql: str
    updated_at: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        created_by = self.created_by

        description = self.description

        id = self.id

        mine = self.mine

        name = self.name

        shared = self.shared

        sql = self.sql

        updated_at = self.updated_at

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "createdBy": created_by,
                "description": description,
                "id": id,
                "mine": mine,
                "name": name,
                "shared": shared,
                "sql": sql,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("createdAt")

        created_by = d.pop("createdBy")

        description = d.pop("description")

        id = d.pop("id")

        mine = d.pop("mine")

        name = d.pop("name")

        shared = d.pop("shared")

        sql = d.pop("sql")

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        saved_query_dto = cls(
            created_at=created_at,
            created_by=created_by,
            description=description,
            id=id,
            mine=mine,
            name=name,
            shared=shared,
            sql=sql,
            updated_at=updated_at,
            schema=schema,
        )

        return saved_query_dto
