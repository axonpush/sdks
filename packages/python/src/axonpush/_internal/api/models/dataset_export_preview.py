from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_estimate import DatasetExportEstimate
    from ..models.dataset_export_exclusion import DatasetExportExclusion
    from ..models.dataset_export_preview_excluded_counts import (
        DatasetExportPreviewExcludedCounts,
    )
    from ..models.dataset_export_preview_record import DatasetExportPreviewRecord
    from ..models.dataset_export_preview_replaced import DatasetExportPreviewReplaced
    from ..models.deid_model_summary import DeidModelSummary
    from ..models.provenance import Provenance


T = TypeVar("T", bound="DatasetExportPreview")


@_attrs_define
class DatasetExportPreview:
    """
    Attributes:
        duration_ms (int): How long the preview took, to estimate the next one
        estimate (DatasetExportEstimate):
        excluded (list[DatasetExportExclusion] | None): The first 20 candidates left out
        excluded_counts (DatasetExportPreviewExcludedCounts): Every scanned candidate left out, by reason
        llm (DeidModelSummary):
        provenance (Provenance):
        records (list[DatasetExportPreviewRecord] | None):
        replaced (DatasetExportPreviewReplaced):
        warnings (list[str] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        blocked (str | Unset): Why a run would fail, e.g. personal data without de-identification
    """

    duration_ms: int
    estimate: DatasetExportEstimate
    excluded: list[DatasetExportExclusion] | None
    excluded_counts: DatasetExportPreviewExcludedCounts
    llm: DeidModelSummary
    provenance: Provenance
    records: list[DatasetExportPreviewRecord] | None
    replaced: DatasetExportPreviewReplaced
    warnings: list[str] | None
    schema: str | Unset = UNSET
    blocked: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_estimate import DatasetExportEstimate
        from ..models.dataset_export_exclusion import DatasetExportExclusion
        from ..models.dataset_export_preview_excluded_counts import (
            DatasetExportPreviewExcludedCounts,
        )
        from ..models.dataset_export_preview_record import DatasetExportPreviewRecord
        from ..models.dataset_export_preview_replaced import (
            DatasetExportPreviewReplaced,
        )
        from ..models.deid_model_summary import DeidModelSummary
        from ..models.provenance import Provenance

        duration_ms = self.duration_ms

        estimate = self.estimate.to_dict()

        excluded: list[dict[str, Any]] | None
        if isinstance(self.excluded, list):
            excluded = []
            for excluded_type_0_item_data in self.excluded:
                excluded_type_0_item = excluded_type_0_item_data.to_dict()
                excluded.append(excluded_type_0_item)

        else:
            excluded = self.excluded

        excluded_counts = self.excluded_counts.to_dict()

        llm = self.llm.to_dict()

        provenance = self.provenance.to_dict()

        records: list[dict[str, Any]] | None
        if isinstance(self.records, list):
            records = []
            for records_type_0_item_data in self.records:
                records_type_0_item = records_type_0_item_data.to_dict()
                records.append(records_type_0_item)

        else:
            records = self.records

        replaced = self.replaced.to_dict()

        warnings: list[str] | None
        if isinstance(self.warnings, list):
            warnings = self.warnings

        else:
            warnings = self.warnings

        schema = self.schema

        blocked = self.blocked

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "durationMs": duration_ms,
                "estimate": estimate,
                "excluded": excluded,
                "excludedCounts": excluded_counts,
                "llm": llm,
                "provenance": provenance,
                "records": records,
                "replaced": replaced,
                "warnings": warnings,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if blocked is not UNSET:
            field_dict["blocked"] = blocked

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_estimate import DatasetExportEstimate
        from ..models.dataset_export_exclusion import DatasetExportExclusion
        from ..models.dataset_export_preview_excluded_counts import (
            DatasetExportPreviewExcludedCounts,
        )
        from ..models.dataset_export_preview_record import DatasetExportPreviewRecord
        from ..models.dataset_export_preview_replaced import (
            DatasetExportPreviewReplaced,
        )
        from ..models.deid_model_summary import DeidModelSummary
        from ..models.provenance import Provenance

        d = dict(src_dict)
        duration_ms = d.pop("durationMs")

        estimate = DatasetExportEstimate.from_dict(d.pop("estimate"))

        def _parse_excluded(data: object) -> list[DatasetExportExclusion] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                excluded_type_0 = []
                _excluded_type_0 = data
                for excluded_type_0_item_data in _excluded_type_0:
                    excluded_type_0_item = DatasetExportExclusion.from_dict(
                        excluded_type_0_item_data
                    )

                    excluded_type_0.append(excluded_type_0_item)

                return excluded_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetExportExclusion] | None, data)

        excluded = _parse_excluded(d.pop("excluded"))

        excluded_counts = DatasetExportPreviewExcludedCounts.from_dict(
            d.pop("excludedCounts")
        )

        llm = DeidModelSummary.from_dict(d.pop("llm"))

        provenance = Provenance.from_dict(d.pop("provenance"))

        def _parse_records(data: object) -> list[DatasetExportPreviewRecord] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                records_type_0 = []
                _records_type_0 = data
                for records_type_0_item_data in _records_type_0:
                    records_type_0_item = DatasetExportPreviewRecord.from_dict(
                        records_type_0_item_data
                    )

                    records_type_0.append(records_type_0_item)

                return records_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetExportPreviewRecord] | None, data)

        records = _parse_records(d.pop("records"))

        replaced = DatasetExportPreviewReplaced.from_dict(d.pop("replaced"))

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

        blocked = d.pop("blocked", UNSET)

        dataset_export_preview = cls(
            duration_ms=duration_ms,
            estimate=estimate,
            excluded=excluded,
            excluded_counts=excluded_counts,
            llm=llm,
            provenance=provenance,
            records=records,
            replaced=replaced,
            warnings=warnings,
            schema=schema,
            blocked=blocked,
        )

        return dataset_export_preview
