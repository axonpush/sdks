from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_report_input_body_status import UpdateReportInputBodyStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateReportInputBody")


@_attrs_define
class UpdateReportInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        note (str | Unset): Markdown, at most 5000 characters
        status (UpdateReportInputBodyStatus | Unset): sent marks the report delivered without email, for share links and
            in-app reading
    """

    schema: str | Unset = UNSET
    note: str | Unset = UNSET
    status: UpdateReportInputBodyStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        note = self.note

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if note is not UNSET:
            field_dict["note"] = note
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        note = d.pop("note", UNSET)

        _status = d.pop("status", UNSET)
        status: UpdateReportInputBodyStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = UpdateReportInputBodyStatus(_status)

        update_report_input_body = cls(
            schema=schema,
            note=note,
            status=status,
        )

        return update_report_input_body
