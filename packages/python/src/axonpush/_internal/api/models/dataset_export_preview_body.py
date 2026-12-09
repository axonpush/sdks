from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_preview_body_format import DatasetExportPreviewBodyFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_gates import DatasetExportGates
    from ..models.dataset_export_schedule import DatasetExportSchedule
    from ..models.dataset_export_source import DatasetExportSource
    from ..models.deid_profile import DeidProfile


T = TypeVar("T", bound="DatasetExportPreviewBody")


@_attrs_define
class DatasetExportPreviewBody:
    """
    Attributes:
        deid (DeidProfile):
        format_ (DatasetExportPreviewBodyFormat):
        gates (DatasetExportGates):
        schedule (DatasetExportSchedule):
        source (DatasetExportSource):
        schema (str | Unset): A URL to the JSON Schema for this object.
        export_id (str | Unset): Use this export's pseudonym salt, so pseudonyms match its runs
        limit (int | Unset): Records to show; default 5
        max_records (int | Unset):
    """

    deid: DeidProfile
    format_: DatasetExportPreviewBodyFormat
    gates: DatasetExportGates
    schedule: DatasetExportSchedule
    source: DatasetExportSource
    schema: str | Unset = UNSET
    export_id: str | Unset = UNSET
    limit: int | Unset = UNSET
    max_records: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_gates import DatasetExportGates
        from ..models.dataset_export_schedule import DatasetExportSchedule
        from ..models.dataset_export_source import DatasetExportSource
        from ..models.deid_profile import DeidProfile

        deid = self.deid.to_dict()

        format_ = self.format_.value

        gates = self.gates.to_dict()

        schedule = self.schedule.to_dict()

        source = self.source.to_dict()

        schema = self.schema

        export_id = self.export_id

        limit = self.limit

        max_records = self.max_records

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deid": deid,
                "format": format_,
                "gates": gates,
                "schedule": schedule,
                "source": source,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if export_id is not UNSET:
            field_dict["exportId"] = export_id
        if limit is not UNSET:
            field_dict["limit"] = limit
        if max_records is not UNSET:
            field_dict["maxRecords"] = max_records

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_gates import DatasetExportGates
        from ..models.dataset_export_schedule import DatasetExportSchedule
        from ..models.dataset_export_source import DatasetExportSource
        from ..models.deid_profile import DeidProfile

        d = dict(src_dict)
        deid = DeidProfile.from_dict(d.pop("deid"))

        format_ = DatasetExportPreviewBodyFormat(d.pop("format"))

        gates = DatasetExportGates.from_dict(d.pop("gates"))

        schedule = DatasetExportSchedule.from_dict(d.pop("schedule"))

        source = DatasetExportSource.from_dict(d.pop("source"))

        schema = d.pop("$schema", UNSET)

        export_id = d.pop("exportId", UNSET)

        limit = d.pop("limit", UNSET)

        max_records = d.pop("maxRecords", UNSET)

        dataset_export_preview_body = cls(
            deid=deid,
            format_=format_,
            gates=gates,
            schedule=schedule,
            source=source,
            schema=schema,
            export_id=export_id,
            limit=limit,
            max_records=max_records,
        )

        return dataset_export_preview_body
