from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppBrandingInputBody")


@_attrs_define
class AppBrandingInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        client_name (str | Unset): Empty clears it
    """

    schema: str | Unset = UNSET
    client_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        client_name = self.client_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if client_name is not UNSET:
            field_dict["clientName"] = client_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        client_name = d.pop("clientName", UNSET)

        app_branding_input_body = cls(
            schema=schema,
            client_name=client_name,
        )

        return app_branding_input_body
