from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportErasure")


@_attrs_define
class DatasetExportErasure:
    """
    Attributes:
        deliveries (int): Deliveries queued again so destinations receive the rewritten files
        pending_runs (int): Queued or running runs, which leave the subject out
        records (int): Records removed from those files
        runs (int): Written runs whose files were rewritten without the subject
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    deliveries: int
    pending_runs: int
    records: int
    runs: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        deliveries = self.deliveries

        pending_runs = self.pending_runs

        records = self.records

        runs = self.runs

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deliveries": deliveries,
                "pendingRuns": pending_runs,
                "records": records,
                "runs": runs,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deliveries = d.pop("deliveries")

        pending_runs = d.pop("pendingRuns")

        records = d.pop("records")

        runs = d.pop("runs")

        schema = d.pop("$schema", UNSET)

        dataset_export_erasure = cls(
            deliveries=deliveries,
            pending_runs=pending_runs,
            records=records,
            runs=runs,
            schema=schema,
        )

        return dataset_export_erasure
