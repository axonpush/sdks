from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_saved_view_input_body_scope import CreateSavedViewInputBodyScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSavedViewInputBody")


@_attrs_define
class CreateSavedViewInputBody:
    """
    Attributes:
        name (str):
        query (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        scope (CreateSavedViewInputBodyScope | Unset):  Default: CreateSavedViewInputBodyScope.TRACES.
        shared (bool | Unset):
    """

    name: str
    query: str
    schema: str | Unset = UNSET
    scope: CreateSavedViewInputBodyScope | Unset = CreateSavedViewInputBodyScope.TRACES
    shared: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        query = self.query

        schema = self.schema

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        shared = self.shared

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "query": query,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if scope is not UNSET:
            field_dict["scope"] = scope
        if shared is not UNSET:
            field_dict["shared"] = shared

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        query = d.pop("query")

        schema = d.pop("$schema", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: CreateSavedViewInputBodyScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = CreateSavedViewInputBodyScope(_scope)

        shared = d.pop("shared", UNSET)

        create_saved_view_input_body = cls(
            name=name,
            query=query,
            schema=schema,
            scope=scope,
            shared=shared,
        )

        return create_saved_view_input_body
