from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.saved_view_dto_scope import SavedViewDTOScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="SavedViewDTO")


@_attrs_define
class SavedViewDTO:
    """
    Attributes:
        can_edit (bool): Whether the caller may rename, share or delete it
        created_at (str):
        created_by (str):
        id (str):
        name (str):
        query (str): The list URL search string
        scope (SavedViewDTOScope):
        shared (bool):
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    can_edit: bool
    created_at: str
    created_by: str
    id: str
    name: str
    query: str
    scope: SavedViewDTOScope
    shared: bool
    updated_at: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        can_edit = self.can_edit

        created_at = self.created_at

        created_by = self.created_by

        id = self.id

        name = self.name

        query = self.query

        scope = self.scope.value

        shared = self.shared

        updated_at = self.updated_at

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "canEdit": can_edit,
                "createdAt": created_at,
                "createdBy": created_by,
                "id": id,
                "name": name,
                "query": query,
                "scope": scope,
                "shared": shared,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        can_edit = d.pop("canEdit")

        created_at = d.pop("createdAt")

        created_by = d.pop("createdBy")

        id = d.pop("id")

        name = d.pop("name")

        query = d.pop("query")

        scope = SavedViewDTOScope(d.pop("scope"))

        shared = d.pop("shared")

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        saved_view_dto = cls(
            can_edit=can_edit,
            created_at=created_at,
            created_by=created_by,
            id=id,
            name=name,
            query=query,
            scope=scope,
            shared=shared,
            updated_at=updated_at,
            schema=schema,
        )

        return saved_view_dto
