from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LogoStatusOutputBody")


@_attrs_define
class LogoStatusOutputBody:
    """
    Attributes:
        has_logo (bool):
        schema (str | Unset): A URL to the JSON Schema for this object.
        logo_version (str | Unset):
    """

    has_logo: bool
    schema: str | Unset = UNSET
    logo_version: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        has_logo = self.has_logo

        schema = self.schema

        logo_version = self.logo_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hasLogo": has_logo,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if logo_version is not UNSET:
            field_dict["logoVersion"] = logo_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        has_logo = d.pop("hasLogo")

        schema = d.pop("$schema", UNSET)

        logo_version = d.pop("logoVersion", UNSET)

        logo_status_output_body = cls(
            has_logo=has_logo,
            schema=schema,
            logo_version=logo_version,
        )

        return logo_status_output_body
