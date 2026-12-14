from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublicBrandingDTO")


@_attrs_define
class PublicBrandingDTO:
    """
    Attributes:
        client_name (str):
        display_name (str):
        has_client_logo (bool):
        has_logo (bool):
        accent_color (str | Unset):
    """

    client_name: str
    display_name: str
    has_client_logo: bool
    has_logo: bool
    accent_color: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        client_name = self.client_name

        display_name = self.display_name

        has_client_logo = self.has_client_logo

        has_logo = self.has_logo

        accent_color = self.accent_color

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "clientName": client_name,
                "displayName": display_name,
                "hasClientLogo": has_client_logo,
                "hasLogo": has_logo,
            }
        )
        if accent_color is not UNSET:
            field_dict["accentColor"] = accent_color

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_name = d.pop("clientName")

        display_name = d.pop("displayName")

        has_client_logo = d.pop("hasClientLogo")

        has_logo = d.pop("hasLogo")

        accent_color = d.pop("accentColor", UNSET)

        public_branding_dto = cls(
            client_name=client_name,
            display_name=display_name,
            has_client_logo=has_client_logo,
            has_logo=has_logo,
            accent_color=accent_color,
        )

        return public_branding_dto
