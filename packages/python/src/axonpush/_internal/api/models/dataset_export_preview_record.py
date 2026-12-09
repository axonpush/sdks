from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportPreviewRecord")


@_attrs_define
class DatasetExportPreviewRecord:
    """
    Attributes:
        bytes_ (int):
        record (Any):
        source_id (str):
        trace_id (str | Unset):
    """

    bytes_: int
    record: Any
    source_id: str
    trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        record = self.record

        source_id = self.source_id

        trace_id = self.trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "record": record,
                "sourceId": source_id,
            }
        )
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        record = d.pop("record")

        source_id = d.pop("sourceId")

        trace_id = d.pop("traceId", UNSET)

        dataset_export_preview_record = cls(
            bytes_=bytes_,
            record=record,
            source_id=source_id,
            trace_id=trace_id,
        )

        return dataset_export_preview_record
