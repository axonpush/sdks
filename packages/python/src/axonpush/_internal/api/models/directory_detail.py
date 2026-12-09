from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.directory_detail_attributes import DirectoryDetailAttributes
    from ..models.directory_related import DirectoryRelated


T = TypeVar("T", bound="DirectoryDetail")


@_attrs_define
class DirectoryDetail:
    """
    Attributes:
        attributes (DirectoryDetailAttributes):
        avatar (None | str):
        email (None | str):
        first_seen (datetime.datetime | None):
        href (None | str):
        id (str):
        last_seen (datetime.datetime | None):
        name (None | str):
        related (list[DirectoryRelated] | None):
        subtitle (None | str):
        type_ (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    attributes: DirectoryDetailAttributes
    avatar: None | str
    email: None | str
    first_seen: datetime.datetime | None
    href: None | str
    id: str
    last_seen: datetime.datetime | None
    name: None | str
    related: list[DirectoryRelated] | None
    subtitle: None | str
    type_: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.directory_detail_attributes import DirectoryDetailAttributes
        from ..models.directory_related import DirectoryRelated

        attributes = self.attributes.to_dict()

        avatar: None | str
        avatar = self.avatar

        email: None | str
        email = self.email

        first_seen: None | str
        if isinstance(self.first_seen, datetime.datetime):
            first_seen = self.first_seen.isoformat()
        else:
            first_seen = self.first_seen

        href: None | str
        href = self.href

        id = self.id

        last_seen: None | str
        if isinstance(self.last_seen, datetime.datetime):
            last_seen = self.last_seen.isoformat()
        else:
            last_seen = self.last_seen

        name: None | str
        name = self.name

        related: list[dict[str, Any]] | None
        if isinstance(self.related, list):
            related = []
            for related_type_0_item_data in self.related:
                related_type_0_item = related_type_0_item_data.to_dict()
                related.append(related_type_0_item)

        else:
            related = self.related

        subtitle: None | str
        subtitle = self.subtitle

        type_ = self.type_

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "attributes": attributes,
                "avatar": avatar,
                "email": email,
                "firstSeen": first_seen,
                "href": href,
                "id": id,
                "lastSeen": last_seen,
                "name": name,
                "related": related,
                "subtitle": subtitle,
                "type": type_,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.directory_detail_attributes import DirectoryDetailAttributes
        from ..models.directory_related import DirectoryRelated

        d = dict(src_dict)
        attributes = DirectoryDetailAttributes.from_dict(d.pop("attributes"))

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

        def _parse_first_seen(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_seen_type_0 = isoparse(data)

                return first_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_seen = _parse_first_seen(d.pop("firstSeen"))

        def _parse_href(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        href = _parse_href(d.pop("href"))

        id = d.pop("id")

        def _parse_last_seen(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_type_0 = isoparse(data)

                return last_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen = _parse_last_seen(d.pop("lastSeen"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_related(data: object) -> list[DirectoryRelated] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                related_type_0 = []
                _related_type_0 = data
                for related_type_0_item_data in _related_type_0:
                    related_type_0_item = DirectoryRelated.from_dict(
                        related_type_0_item_data
                    )

                    related_type_0.append(related_type_0_item)

                return related_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DirectoryRelated] | None, data)

        related = _parse_related(d.pop("related"))

        def _parse_subtitle(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subtitle = _parse_subtitle(d.pop("subtitle"))

        type_ = d.pop("type")

        schema = d.pop("$schema", UNSET)

        directory_detail = cls(
            attributes=attributes,
            avatar=avatar,
            email=email,
            first_seen=first_seen,
            href=href,
            id=id,
            last_seen=last_seen,
            name=name,
            related=related,
            subtitle=subtitle,
            type_=type_,
            schema=schema,
        )

        return directory_detail
