from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MemberAPIKeyDTO")


@_attrs_define
class MemberAPIKeyDTO:
    """
    Attributes:
        app_id (None | str):
        created_at (str):
        key_id (str):
        last_used_at (None | str):
        name (str):
        prefix (str):
        scopes (list[str] | None):
    """

    app_id: None | str
    created_at: str
    key_id: str
    last_used_at: None | str
    name: str
    prefix: str
    scopes: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        app_id: None | str
        app_id = self.app_id

        created_at = self.created_at

        key_id = self.key_id

        last_used_at: None | str
        last_used_at = self.last_used_at

        name = self.name

        prefix = self.prefix

        scopes: list[str] | None
        if isinstance(self.scopes, list):
            scopes = self.scopes

        else:
            scopes = self.scopes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "createdAt": created_at,
                "keyId": key_id,
                "lastUsedAt": last_used_at,
                "name": name,
                "prefix": prefix,
                "scopes": scopes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_app_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        app_id = _parse_app_id(d.pop("appId"))

        created_at = d.pop("createdAt")

        key_id = d.pop("keyId")

        def _parse_last_used_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_used_at = _parse_last_used_at(d.pop("lastUsedAt"))

        name = d.pop("name")

        prefix = d.pop("prefix")

        def _parse_scopes(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scopes_type_0 = cast(list[str], data)

                return scopes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        scopes = _parse_scopes(d.pop("scopes"))

        member_api_key_dto = cls(
            app_id=app_id,
            created_at=created_at,
            key_id=key_id,
            last_used_at=last_used_at,
            name=name,
            prefix=prefix,
            scopes=scopes,
        )

        return member_api_key_dto
