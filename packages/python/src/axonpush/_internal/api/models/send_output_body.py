from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_dto import ReportDTO


T = TypeVar("T", bound="SendOutputBody")


@_attrs_define
class SendOutputBody:
    """
    Attributes:
        delivered (int):
        failed (int):
        report (ReportDTO):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    delivered: int
    failed: int
    report: ReportDTO
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_dto import ReportDTO

        delivered = self.delivered

        failed = self.failed

        report = self.report.to_dict()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "delivered": delivered,
                "failed": failed,
                "report": report,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_dto import ReportDTO

        d = dict(src_dict)
        delivered = d.pop("delivered")

        failed = d.pop("failed")

        report = ReportDTO.from_dict(d.pop("report"))

        schema = d.pop("$schema", UNSET)

        send_output_body = cls(
            delivered=delivered,
            failed=failed,
            report=report,
            schema=schema,
        )

        return send_output_body
