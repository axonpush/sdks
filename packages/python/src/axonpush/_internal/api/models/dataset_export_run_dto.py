from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_run_dto_status import DatasetExportRunDTOStatus
from ..models.dataset_export_run_dto_trigger import DatasetExportRunDTOTrigger
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_counts import DatasetExportCounts
    from ..models.dataset_export_run_dto_replaced import DatasetExportRunDTOReplaced
    from ..models.dataset_export_time_range import DatasetExportTimeRange


T = TypeVar("T", bound="DatasetExportRunDTO")


@_attrs_define
class DatasetExportRunDTO:
    """
    Attributes:
        bytes_ (int):
        counts (DatasetExportCounts):
        created_at (str):
        export_id (str):
        id (str):
        record_count (int):
        replaced (DatasetExportRunDTOReplaced): Values de-identified, by category
        source_time_range (DatasetExportTimeRange):
        status (DatasetExportRunDTOStatus): delivering: written, deliveries outstanding; delivery_failed: a destination
            gave up, see error
        trigger (DatasetExportRunDTOTrigger):
        version (int):
        warnings (list[str] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        created_by (str | Unset):
        error (str | Unset):
        finished_at (str | Unset):
        started_at (str | Unset):
    """

    bytes_: int
    counts: DatasetExportCounts
    created_at: str
    export_id: str
    id: str
    record_count: int
    replaced: DatasetExportRunDTOReplaced
    source_time_range: DatasetExportTimeRange
    status: DatasetExportRunDTOStatus
    trigger: DatasetExportRunDTOTrigger
    version: int
    warnings: list[str] | None
    schema: str | Unset = UNSET
    created_by: str | Unset = UNSET
    error: str | Unset = UNSET
    finished_at: str | Unset = UNSET
    started_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_counts import DatasetExportCounts
        from ..models.dataset_export_run_dto_replaced import DatasetExportRunDTOReplaced
        from ..models.dataset_export_time_range import DatasetExportTimeRange

        bytes_ = self.bytes_

        counts = self.counts.to_dict()

        created_at = self.created_at

        export_id = self.export_id

        id = self.id

        record_count = self.record_count

        replaced = self.replaced.to_dict()

        source_time_range = self.source_time_range.to_dict()

        status = self.status.value

        trigger = self.trigger.value

        version = self.version

        warnings: list[str] | None
        if isinstance(self.warnings, list):
            warnings = self.warnings

        else:
            warnings = self.warnings

        schema = self.schema

        created_by = self.created_by

        error = self.error

        finished_at = self.finished_at

        started_at = self.started_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "counts": counts,
                "createdAt": created_at,
                "exportId": export_id,
                "id": id,
                "recordCount": record_count,
                "replaced": replaced,
                "sourceTimeRange": source_time_range,
                "status": status,
                "trigger": trigger,
                "version": version,
                "warnings": warnings,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if error is not UNSET:
            field_dict["error"] = error
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_counts import DatasetExportCounts
        from ..models.dataset_export_run_dto_replaced import DatasetExportRunDTOReplaced
        from ..models.dataset_export_time_range import DatasetExportTimeRange

        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        counts = DatasetExportCounts.from_dict(d.pop("counts"))

        created_at = d.pop("createdAt")

        export_id = d.pop("exportId")

        id = d.pop("id")

        record_count = d.pop("recordCount")

        replaced = DatasetExportRunDTOReplaced.from_dict(d.pop("replaced"))

        source_time_range = DatasetExportTimeRange.from_dict(d.pop("sourceTimeRange"))

        status = DatasetExportRunDTOStatus(d.pop("status"))

        trigger = DatasetExportRunDTOTrigger(d.pop("trigger"))

        version = d.pop("version")

        def _parse_warnings(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = cast(list[str], data)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        warnings = _parse_warnings(d.pop("warnings"))

        schema = d.pop("$schema", UNSET)

        created_by = d.pop("createdBy", UNSET)

        error = d.pop("error", UNSET)

        finished_at = d.pop("finishedAt", UNSET)

        started_at = d.pop("startedAt", UNSET)

        dataset_export_run_dto = cls(
            bytes_=bytes_,
            counts=counts,
            created_at=created_at,
            export_id=export_id,
            id=id,
            record_count=record_count,
            replaced=replaced,
            source_time_range=source_time_range,
            status=status,
            trigger=trigger,
            version=version,
            warnings=warnings,
            schema=schema,
            created_by=created_by,
            error=error,
            finished_at=finished_at,
            started_at=started_at,
        )

        return dataset_export_run_dto
