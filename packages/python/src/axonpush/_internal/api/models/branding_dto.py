from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_branding_dto import AppBrandingDTO


T = TypeVar("T", bound="BrandingDTO")


@_attrs_define
class BrandingDTO:
    """
    Attributes:
        apps (list[AppBrandingDTO] | None): Client-facing names of the applications the caller may see
        display_name (str): Studio name shown to clients; the organisation name when unset
        has_logo (bool):
        timezone (str): IANA zone that report months follow; UTC when unset
        schema (str | Unset): A URL to the JSON Schema for this object.
        accent_color (str | Unset): #rrggbb
        logo_version (str | Unset): Changes whenever the logo changes; append to the logo URL to bust caches
    """

    apps: list[AppBrandingDTO] | None
    display_name: str
    has_logo: bool
    timezone: str
    schema: str | Unset = UNSET
    accent_color: str | Unset = UNSET
    logo_version: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.app_branding_dto import AppBrandingDTO

        apps: list[dict[str, Any]] | None
        if isinstance(self.apps, list):
            apps = []
            for apps_type_0_item_data in self.apps:
                apps_type_0_item = apps_type_0_item_data.to_dict()
                apps.append(apps_type_0_item)

        else:
            apps = self.apps

        display_name = self.display_name

        has_logo = self.has_logo

        timezone = self.timezone

        schema = self.schema

        accent_color = self.accent_color

        logo_version = self.logo_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "apps": apps,
                "displayName": display_name,
                "hasLogo": has_logo,
                "timezone": timezone,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if accent_color is not UNSET:
            field_dict["accentColor"] = accent_color
        if logo_version is not UNSET:
            field_dict["logoVersion"] = logo_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_branding_dto import AppBrandingDTO

        d = dict(src_dict)

        def _parse_apps(data: object) -> list[AppBrandingDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                apps_type_0 = []
                _apps_type_0 = data
                for apps_type_0_item_data in _apps_type_0:
                    apps_type_0_item = AppBrandingDTO.from_dict(apps_type_0_item_data)

                    apps_type_0.append(apps_type_0_item)

                return apps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AppBrandingDTO] | None, data)

        apps = _parse_apps(d.pop("apps"))

        display_name = d.pop("displayName")

        has_logo = d.pop("hasLogo")

        timezone = d.pop("timezone")

        schema = d.pop("$schema", UNSET)

        accent_color = d.pop("accentColor", UNSET)

        logo_version = d.pop("logoVersion", UNSET)

        branding_dto = cls(
            apps=apps,
            display_name=display_name,
            has_logo=has_logo,
            timezone=timezone,
            schema=schema,
            accent_color=accent_color,
            logo_version=logo_version,
        )

        return branding_dto
