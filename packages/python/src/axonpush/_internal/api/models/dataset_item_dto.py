from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_item_dto_metadata import DatasetItemDTOMetadata


T = TypeVar("T", bound="DatasetItemDTO")


@_attrs_define
class DatasetItemDTO:
    """
    Attributes:
        created_at (str):
        id (str):
        input_ (Any):
        metadata (DatasetItemDTOMetadata):
        version (int): Dataset version this revision of the item first appeared in
        schema (str | Unset): A URL to the JSON Schema for this object.
        expected_output (Any | Unset):
        source_span_id (str | Unset):
        source_trace_id (str | Unset):
    """

    created_at: str
    id: str
    input_: Any
    metadata: DatasetItemDTOMetadata
    version: int
    schema: str | Unset = UNSET
    expected_output: Any | Unset = UNSET
    source_span_id: str | Unset = UNSET
    source_trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_item_dto_metadata import DatasetItemDTOMetadata

        created_at = self.created_at

        id = self.id

        input_ = self.input_

        metadata = self.metadata.to_dict()

        version = self.version

        schema = self.schema

        expected_output = self.expected_output

        source_span_id = self.source_span_id

        source_trace_id = self.source_trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "id": id,
                "input": input_,
                "metadata": metadata,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if expected_output is not UNSET:
            field_dict["expectedOutput"] = expected_output
        if source_span_id is not UNSET:
            field_dict["sourceSpanId"] = source_span_id
        if source_trace_id is not UNSET:
            field_dict["sourceTraceId"] = source_trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_item_dto_metadata import DatasetItemDTOMetadata

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        id = d.pop("id")

        input_ = d.pop("input")

        metadata = DatasetItemDTOMetadata.from_dict(d.pop("metadata"))

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        expected_output = d.pop("expectedOutput", UNSET)

        source_span_id = d.pop("sourceSpanId", UNSET)

        source_trace_id = d.pop("sourceTraceId", UNSET)

        dataset_item_dto = cls(
            created_at=created_at,
            id=id,
            input_=input_,
            metadata=metadata,
            version=version,
            schema=schema,
            expected_output=expected_output,
            source_span_id=source_span_id,
            source_trace_id=source_trace_id,
        )

        return dataset_item_dto
