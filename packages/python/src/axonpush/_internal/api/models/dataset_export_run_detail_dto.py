from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_run_detail_dto_status import (
    DatasetExportRunDetailDTOStatus,
)
from ..models.dataset_export_run_detail_dto_trigger import (
    DatasetExportRunDetailDTOTrigger,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_counts import DatasetExportCounts
    from ..models.dataset_export_delivery_dto import DatasetExportDeliveryDTO
    from ..models.dataset_export_file_dto import DatasetExportFileDTO
    from ..models.dataset_export_run_detail_dto_replaced import (
        DatasetExportRunDetailDTOReplaced,
    )
    from ..models.dataset_export_time_range import DatasetExportTimeRange
    from ..models.export_lineage import ExportLineage


T = TypeVar("T", bound="DatasetExportRunDetailDTO")


@_attrs_define
class DatasetExportRunDetailDTO:
    """
    Attributes:
        bytes_ (int):
        counts (DatasetExportCounts):
        created_at (str):
        deliveries (list[DatasetExportDeliveryDTO] | None):
        export_id (str):
        files (list[DatasetExportFileDTO] | None):
        id (str):
        lineage (list[ExportLineage] | None): Where the first records came from, in file and row order (at most 100);
            the lineage files hold every record
        record_count (int):
        replaced (DatasetExportRunDetailDTOReplaced): Values de-identified, by category
        source_time_range (DatasetExportTimeRange):
        status (DatasetExportRunDetailDTOStatus): delivering: written, deliveries outstanding; delivery_failed: a
            destination gave up, see error
        trigger (DatasetExportRunDetailDTOTrigger):
        version (int):
        warnings (list[str] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        created_by (str | Unset):
        error (str | Unset):
        finished_at (str | Unset):
        manifest (Any | Unset):
        started_at (str | Unset):
    """

    bytes_: int
    counts: DatasetExportCounts
    created_at: str
    deliveries: list[DatasetExportDeliveryDTO] | None
    export_id: str
    files: list[DatasetExportFileDTO] | None
    id: str
    lineage: list[ExportLineage] | None
    record_count: int
    replaced: DatasetExportRunDetailDTOReplaced
    source_time_range: DatasetExportTimeRange
    status: DatasetExportRunDetailDTOStatus
    trigger: DatasetExportRunDetailDTOTrigger
    version: int
    warnings: list[str] | None
    schema: str | Unset = UNSET
    created_by: str | Unset = UNSET
    error: str | Unset = UNSET
    finished_at: str | Unset = UNSET
    manifest: Any | Unset = UNSET
    started_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_counts import DatasetExportCounts
        from ..models.dataset_export_delivery_dto import DatasetExportDeliveryDTO
        from ..models.dataset_export_file_dto import DatasetExportFileDTO
        from ..models.dataset_export_run_detail_dto_replaced import (
            DatasetExportRunDetailDTOReplaced,
        )
        from ..models.dataset_export_time_range import DatasetExportTimeRange
        from ..models.export_lineage import ExportLineage

        bytes_ = self.bytes_

        counts = self.counts.to_dict()

        created_at = self.created_at

        deliveries: list[dict[str, Any]] | None
        if isinstance(self.deliveries, list):
            deliveries = []
            for deliveries_type_0_item_data in self.deliveries:
                deliveries_type_0_item = deliveries_type_0_item_data.to_dict()
                deliveries.append(deliveries_type_0_item)

        else:
            deliveries = self.deliveries

        export_id = self.export_id

        files: list[dict[str, Any]] | None
        if isinstance(self.files, list):
            files = []
            for files_type_0_item_data in self.files:
                files_type_0_item = files_type_0_item_data.to_dict()
                files.append(files_type_0_item)

        else:
            files = self.files

        id = self.id

        lineage: list[dict[str, Any]] | None
        if isinstance(self.lineage, list):
            lineage = []
            for lineage_type_0_item_data in self.lineage:
                lineage_type_0_item = lineage_type_0_item_data.to_dict()
                lineage.append(lineage_type_0_item)

        else:
            lineage = self.lineage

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

        manifest = self.manifest

        started_at = self.started_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "counts": counts,
                "createdAt": created_at,
                "deliveries": deliveries,
                "exportId": export_id,
                "files": files,
                "id": id,
                "lineage": lineage,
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
        if manifest is not UNSET:
            field_dict["manifest"] = manifest
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_counts import DatasetExportCounts
        from ..models.dataset_export_delivery_dto import DatasetExportDeliveryDTO
        from ..models.dataset_export_file_dto import DatasetExportFileDTO
        from ..models.dataset_export_run_detail_dto_replaced import (
            DatasetExportRunDetailDTOReplaced,
        )
        from ..models.dataset_export_time_range import DatasetExportTimeRange
        from ..models.export_lineage import ExportLineage

        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        counts = DatasetExportCounts.from_dict(d.pop("counts"))

        created_at = d.pop("createdAt")

        def _parse_deliveries(data: object) -> list[DatasetExportDeliveryDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                deliveries_type_0 = []
                _deliveries_type_0 = data
                for deliveries_type_0_item_data in _deliveries_type_0:
                    deliveries_type_0_item = DatasetExportDeliveryDTO.from_dict(
                        deliveries_type_0_item_data
                    )

                    deliveries_type_0.append(deliveries_type_0_item)

                return deliveries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetExportDeliveryDTO] | None, data)

        deliveries = _parse_deliveries(d.pop("deliveries"))

        export_id = d.pop("exportId")

        def _parse_files(data: object) -> list[DatasetExportFileDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                files_type_0 = []
                _files_type_0 = data
                for files_type_0_item_data in _files_type_0:
                    files_type_0_item = DatasetExportFileDTO.from_dict(
                        files_type_0_item_data
                    )

                    files_type_0.append(files_type_0_item)

                return files_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetExportFileDTO] | None, data)

        files = _parse_files(d.pop("files"))

        id = d.pop("id")

        def _parse_lineage(data: object) -> list[ExportLineage] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lineage_type_0 = []
                _lineage_type_0 = data
                for lineage_type_0_item_data in _lineage_type_0:
                    lineage_type_0_item = ExportLineage.from_dict(
                        lineage_type_0_item_data
                    )

                    lineage_type_0.append(lineage_type_0_item)

                return lineage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ExportLineage] | None, data)

        lineage = _parse_lineage(d.pop("lineage"))

        record_count = d.pop("recordCount")

        replaced = DatasetExportRunDetailDTOReplaced.from_dict(d.pop("replaced"))

        source_time_range = DatasetExportTimeRange.from_dict(d.pop("sourceTimeRange"))

        status = DatasetExportRunDetailDTOStatus(d.pop("status"))

        trigger = DatasetExportRunDetailDTOTrigger(d.pop("trigger"))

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

        manifest = d.pop("manifest", UNSET)

        started_at = d.pop("startedAt", UNSET)

        dataset_export_run_detail_dto = cls(
            bytes_=bytes_,
            counts=counts,
            created_at=created_at,
            deliveries=deliveries,
            export_id=export_id,
            files=files,
            id=id,
            lineage=lineage,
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
            manifest=manifest,
            started_at=started_at,
        )

        return dataset_export_run_detail_dto
