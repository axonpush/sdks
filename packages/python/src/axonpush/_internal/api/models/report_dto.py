from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.report_dto_status import ReportDTOStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_data import ReportData
    from ..models.send_dto import SendDTO


T = TypeVar("T", bound="ReportDTO")


@_attrs_define
class ReportDTO:
    """
    Attributes:
        app_id (str):
        generated_at (datetime.datetime):
        headlines (list[str] | None):
        note (str): Studio note, markdown; render it sanitized
        period (str): Month, YYYY-MM
        period_end (datetime.datetime):
        period_start (datetime.datetime):
        report_id (str):
        status (ReportDTOStatus):
        timezone (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        data (ReportData | Unset):
        last_send (SendDTO | Unset):
        sent_at (datetime.datetime | Unset):
    """

    app_id: str
    generated_at: datetime.datetime
    headlines: list[str] | None
    note: str
    period: str
    period_end: datetime.datetime
    period_start: datetime.datetime
    report_id: str
    status: ReportDTOStatus
    timezone: str
    schema: str | Unset = UNSET
    data: ReportData | Unset = UNSET
    last_send: SendDTO | Unset = UNSET
    sent_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_data import ReportData
        from ..models.send_dto import SendDTO

        app_id = self.app_id

        generated_at = self.generated_at.isoformat()

        headlines: list[str] | None
        if isinstance(self.headlines, list):
            headlines = self.headlines

        else:
            headlines = self.headlines

        note = self.note

        period = self.period

        period_end = self.period_end.isoformat()

        period_start = self.period_start.isoformat()

        report_id = self.report_id

        status = self.status.value

        timezone = self.timezone

        schema = self.schema

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        last_send: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_send, Unset):
            last_send = self.last_send.to_dict()

        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "generatedAt": generated_at,
                "headlines": headlines,
                "note": note,
                "period": period,
                "periodEnd": period_end,
                "periodStart": period_start,
                "reportId": report_id,
                "status": status,
                "timezone": timezone,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if data is not UNSET:
            field_dict["data"] = data
        if last_send is not UNSET:
            field_dict["lastSend"] = last_send
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_data import ReportData
        from ..models.send_dto import SendDTO

        d = dict(src_dict)
        app_id = d.pop("appId")

        generated_at = isoparse(d.pop("generatedAt"))

        def _parse_headlines(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                headlines_type_0 = cast(list[str], data)

                return headlines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        headlines = _parse_headlines(d.pop("headlines"))

        note = d.pop("note")

        period = d.pop("period")

        period_end = isoparse(d.pop("periodEnd"))

        period_start = isoparse(d.pop("periodStart"))

        report_id = d.pop("reportId")

        status = ReportDTOStatus(d.pop("status"))

        timezone = d.pop("timezone")

        schema = d.pop("$schema", UNSET)

        _data = d.pop("data", UNSET)
        data: ReportData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = ReportData.from_dict(_data)

        _last_send = d.pop("lastSend", UNSET)
        last_send: SendDTO | Unset
        if isinstance(_last_send, Unset):
            last_send = UNSET
        else:
            last_send = SendDTO.from_dict(_last_send)

        _sent_at = d.pop("sentAt", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at, Unset):
            sent_at = UNSET
        else:
            sent_at = isoparse(_sent_at)

        report_dto = cls(
            app_id=app_id,
            generated_at=generated_at,
            headlines=headlines,
            note=note,
            period=period,
            period_end=period_end,
            period_start=period_start,
            report_id=report_id,
            status=status,
            timezone=timezone,
            schema=schema,
            data=data,
            last_send=last_send,
            sent_at=sent_at,
        )

        return report_dto
