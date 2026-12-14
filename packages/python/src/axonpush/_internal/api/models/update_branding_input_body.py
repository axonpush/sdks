from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateBrandingInputBody")


@_attrs_define
class UpdateBrandingInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        accent_color (str | Unset): #rrggbb; empty clears it
        display_name (str | Unset): Empty clears it
        timezone (str | Unset): IANA zone such as Europe/London; empty means UTC
    """

    schema: str | Unset = UNSET
    accent_color: str | Unset = UNSET
    display_name: str | Unset = UNSET
    timezone: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        accent_color = self.accent_color

        display_name = self.display_name

        timezone = self.timezone

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if accent_color is not UNSET:
            field_dict["accentColor"] = accent_color
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        accent_color = d.pop("accentColor", UNSET)

        display_name = d.pop("displayName", UNSET)

        timezone = d.pop("timezone", UNSET)

        update_branding_input_body = cls(
            schema=schema,
            accent_color=accent_color,
            display_name=display_name,
            timezone=timezone,
        )

        return update_branding_input_body
