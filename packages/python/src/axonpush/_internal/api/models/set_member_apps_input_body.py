from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetMemberAppsInputBody")


@_attrs_define
class SetMemberAppsInputBody:
    """
    Attributes:
        app_ids (list[str] | None): Applications the client may see; replaces the current set
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    app_ids: list[str] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        app_ids: list[str] | None
        if isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appIds": app_ids,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_app_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                app_ids_type_0 = cast(list[str], data)

                return app_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        app_ids = _parse_app_ids(d.pop("appIds"))

        schema = d.pop("$schema", UNSET)

        set_member_apps_input_body = cls(
            app_ids=app_ids,
            schema=schema,
        )

        return set_member_apps_input_body
