from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sections import Sections


T = TypeVar("T", bound="SettingsDTO")


@_attrs_define
class SettingsDTO:
    """
    Attributes:
        app_id (str):
        auto_send (bool): Email the report as soon as it is generated; otherwise it waits for review
        enabled (bool): Generate a draft on the 1st of each month
        recipients (list[str] | None):
        sections (Sections):
        schema (str | Unset): A URL to the JSON Schema for this object.
        updated_at (datetime.datetime | Unset):
    """

    app_id: str
    auto_send: bool
    enabled: bool
    recipients: list[str] | None
    sections: Sections
    schema: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.sections import Sections

        app_id = self.app_id

        auto_send = self.auto_send

        enabled = self.enabled

        recipients: list[str] | None
        if isinstance(self.recipients, list):
            recipients = self.recipients

        else:
            recipients = self.recipients

        sections = self.sections.to_dict()

        schema = self.schema

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "autoSend": auto_send,
                "enabled": enabled,
                "recipients": recipients,
                "sections": sections,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sections import Sections

        d = dict(src_dict)
        app_id = d.pop("appId")

        auto_send = d.pop("autoSend")

        enabled = d.pop("enabled")

        def _parse_recipients(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                recipients_type_0 = cast(list[str], data)

                return recipients_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        recipients = _parse_recipients(d.pop("recipients"))

        sections = Sections.from_dict(d.pop("sections"))

        schema = d.pop("$schema", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        settings_dto = cls(
            app_id=app_id,
            auto_send=auto_send,
            enabled=enabled,
            recipients=recipients,
            sections=sections,
            schema=schema,
            updated_at=updated_at,
        )

        return settings_dto
