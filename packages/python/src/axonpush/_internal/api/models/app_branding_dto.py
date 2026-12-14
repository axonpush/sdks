from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppBrandingDTO")


@_attrs_define
class AppBrandingDTO:
    """
    Attributes:
        app_id (str):
        app_name (str):
        has_logo (bool):
        schema (str | Unset): A URL to the JSON Schema for this object.
        client_name (str | Unset): Client-facing name; the app name when unset
        logo_version (str | Unset):
    """

    app_id: str
    app_name: str
    has_logo: bool
    schema: str | Unset = UNSET
    client_name: str | Unset = UNSET
    logo_version: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        app_name = self.app_name

        has_logo = self.has_logo

        schema = self.schema

        client_name = self.client_name

        logo_version = self.logo_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "appName": app_name,
                "hasLogo": has_logo,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if client_name is not UNSET:
            field_dict["clientName"] = client_name
        if logo_version is not UNSET:
            field_dict["logoVersion"] = logo_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("appId")

        app_name = d.pop("appName")

        has_logo = d.pop("hasLogo")

        schema = d.pop("$schema", UNSET)

        client_name = d.pop("clientName", UNSET)

        logo_version = d.pop("logoVersion", UNSET)

        app_branding_dto = cls(
            app_id=app_id,
            app_name=app_name,
            has_logo=has_logo,
            schema=schema,
            client_name=client_name,
            logo_version=logo_version,
        )

        return app_branding_dto
