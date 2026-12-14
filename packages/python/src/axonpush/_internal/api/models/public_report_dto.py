from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_branding_dto import PublicBrandingDTO
    from ..models.report_data import ReportData


T = TypeVar("T", bound="PublicReportDTO")


@_attrs_define
class PublicReportDTO:
    """
    Attributes:
        branding (PublicBrandingDTO):
        data (ReportData):
        note (str): Studio note, markdown; render it sanitized
        period (str):
        period_end (datetime.datetime):
        period_start (datetime.datetime):
        timezone (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        sent_at (datetime.datetime | Unset):
    """

    branding: PublicBrandingDTO
    data: ReportData
    note: str
    period: str
    period_end: datetime.datetime
    period_start: datetime.datetime
    timezone: str
    schema: str | Unset = UNSET
    sent_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.public_branding_dto import PublicBrandingDTO
        from ..models.report_data import ReportData

        branding = self.branding.to_dict()

        data = self.data.to_dict()

        note = self.note

        period = self.period

        period_end = self.period_end.isoformat()

        period_start = self.period_start.isoformat()

        timezone = self.timezone

        schema = self.schema

        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "branding": branding,
                "data": data,
                "note": note,
                "period": period,
                "periodEnd": period_end,
                "periodStart": period_start,
                "timezone": timezone,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.public_branding_dto import PublicBrandingDTO
        from ..models.report_data import ReportData

        d = dict(src_dict)
        branding = PublicBrandingDTO.from_dict(d.pop("branding"))

        data = ReportData.from_dict(d.pop("data"))

        note = d.pop("note")

        period = d.pop("period")

        period_end = isoparse(d.pop("periodEnd"))

        period_start = isoparse(d.pop("periodStart"))

        timezone = d.pop("timezone")

        schema = d.pop("$schema", UNSET)

        _sent_at = d.pop("sentAt", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at, Unset):
            sent_at = UNSET
        else:
            sent_at = isoparse(_sent_at)

        public_report_dto = cls(
            branding=branding,
            data=data,
            note=note,
            period=period,
            period_end=period_end,
            period_start=period_start,
            timezone=timezone,
            schema=schema,
            sent_at=sent_at,
        )

        return public_report_dto
