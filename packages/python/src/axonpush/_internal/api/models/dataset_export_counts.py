from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_counts_excluded import DatasetExportCountsExcluded


T = TypeVar("T", bound="DatasetExportCounts")


@_attrs_define
class DatasetExportCounts:
    """
    Attributes:
        bytes_ (int):
        candidates (int):
        excluded (DatasetExportCountsExcluded):
        files (int):
        records (int):
    """

    bytes_: int
    candidates: int
    excluded: DatasetExportCountsExcluded
    files: int
    records: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_counts_excluded import DatasetExportCountsExcluded

        bytes_ = self.bytes_

        candidates = self.candidates

        excluded = self.excluded.to_dict()

        files = self.files

        records = self.records

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "candidates": candidates,
                "excluded": excluded,
                "files": files,
                "records": records,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_counts_excluded import DatasetExportCountsExcluded

        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        candidates = d.pop("candidates")

        excluded = DatasetExportCountsExcluded.from_dict(d.pop("excluded"))

        files = d.pop("files")

        records = d.pop("records")

        dataset_export_counts = cls(
            bytes_=bytes_,
            candidates=candidates,
            excluded=excluded,
            files=files,
            records=records,
        )

        return dataset_export_counts
