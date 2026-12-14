from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_settings_input_body_sections import (
        UpdateSettingsInputBodySections,
    )


T = TypeVar("T", bound="UpdateSettingsInputBody")


@_attrs_define
class UpdateSettingsInputBody:
    """
    Attributes:
        auto_send (bool):
        enabled (bool):
        recipients (list[str] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        sections (UpdateSettingsInputBodySections | Unset): reliability, failures, latency, spend, outcomes, changes; an
            omitted section stays on
    """

    auto_send: bool
    enabled: bool
    recipients: list[str] | None
    schema: str | Unset = UNSET
    sections: UpdateSettingsInputBodySections | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_settings_input_body_sections import (
            UpdateSettingsInputBodySections,
        )

        auto_send = self.auto_send

        enabled = self.enabled

        recipients: list[str] | None
        if isinstance(self.recipients, list):
            recipients = self.recipients

        else:
            recipients = self.recipients

        schema = self.schema

        sections: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sections, Unset):
            sections = self.sections.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "autoSend": auto_send,
                "enabled": enabled,
                "recipients": recipients,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if sections is not UNSET:
            field_dict["sections"] = sections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_settings_input_body_sections import (
            UpdateSettingsInputBodySections,
        )

        d = dict(src_dict)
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

        schema = d.pop("$schema", UNSET)

        _sections = d.pop("sections", UNSET)
        sections: UpdateSettingsInputBodySections | Unset
        if isinstance(_sections, Unset):
            sections = UNSET
        else:
            sections = UpdateSettingsInputBodySections.from_dict(_sections)

        update_settings_input_body = cls(
            auto_send=auto_send,
            enabled=enabled,
            recipients=recipients,
            schema=schema,
            sections=sections,
        )

        return update_settings_input_body
