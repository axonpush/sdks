from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectoryEntry")


@_attrs_define
class DirectoryEntry:
    """
    Attributes:
        avatar (None | str):
        email (None | str):
        href (None | str):
        id (str):
        name (None | str):
        subtitle (None | str):
        type_ (str):
    """

    avatar: None | str
    email: None | str
    href: None | str
    id: str
    name: None | str
    subtitle: None | str
    type_: str

    def to_dict(self) -> dict[str, Any]:
        avatar: None | str
        avatar = self.avatar

        email: None | str
        email = self.email

        href: None | str
        href = self.href

        id = self.id

        name: None | str
        name = self.name

        subtitle: None | str
        subtitle = self.subtitle

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "avatar": avatar,
                "email": email,
                "href": href,
                "id": id,
                "name": name,
                "subtitle": subtitle,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_avatar(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        avatar = _parse_avatar(d.pop("avatar"))

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))

        def _parse_href(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        href = _parse_href(d.pop("href"))

        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_subtitle(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subtitle = _parse_subtitle(d.pop("subtitle"))

        type_ = d.pop("type")

        directory_entry = cls(
            avatar=avatar,
            email=email,
            href=href,
            id=id,
            name=name,
            subtitle=subtitle,
            type_=type_,
        )

        return directory_entry
