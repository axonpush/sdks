from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_dto import ReportDTO


T = TypeVar("T", bound="ListReportsOutputBody")


@_attrs_define
class ListReportsOutputBody:
    """
    Attributes:
        reports (list[ReportDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    reports: list[ReportDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_dto import ReportDTO

        reports: list[dict[str, Any]] | None
        if isinstance(self.reports, list):
            reports = []
            for reports_type_0_item_data in self.reports:
                reports_type_0_item = reports_type_0_item_data.to_dict()
                reports.append(reports_type_0_item)

        else:
            reports = self.reports

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reports": reports,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_dto import ReportDTO

        d = dict(src_dict)

        def _parse_reports(data: object) -> list[ReportDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reports_type_0 = []
                _reports_type_0 = data
                for reports_type_0_item_data in _reports_type_0:
                    reports_type_0_item = ReportDTO.from_dict(reports_type_0_item_data)

                    reports_type_0.append(reports_type_0_item)

                return reports_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportDTO] | None, data)

        reports = _parse_reports(d.pop("reports"))

        schema = d.pop("$schema", UNSET)

        list_reports_output_body = cls(
            reports=reports,
            schema=schema,
        )

        return list_reports_output_body
