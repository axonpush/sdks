from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.new_item_metadata import NewItemMetadata


T = TypeVar("T", bound="NewItem")


@_attrs_define
class NewItem:
    """
    Attributes:
        input_ (Any): Any JSON value: text, an object of variables or chat messages
        schema (str | Unset): A URL to the JSON Schema for this object.
        expected_output (Any | Unset):
        metadata (NewItemMetadata | Unset):
        source_span_id (str | Unset):
        source_trace_id (str | Unset):
    """

    input_: Any
    schema: str | Unset = UNSET
    expected_output: Any | Unset = UNSET
    metadata: NewItemMetadata | Unset = UNSET
    source_span_id: str | Unset = UNSET
    source_trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.new_item_metadata import NewItemMetadata

        input_ = self.input_

        schema = self.schema

        expected_output = self.expected_output

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        source_span_id = self.source_span_id

        source_trace_id = self.source_trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "input": input_,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if expected_output is not UNSET:
            field_dict["expectedOutput"] = expected_output
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if source_span_id is not UNSET:
            field_dict["sourceSpanId"] = source_span_id
        if source_trace_id is not UNSET:
            field_dict["sourceTraceId"] = source_trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.new_item_metadata import NewItemMetadata

        d = dict(src_dict)
        input_ = d.pop("input")

        schema = d.pop("$schema", UNSET)

        expected_output = d.pop("expectedOutput", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: NewItemMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = NewItemMetadata.from_dict(_metadata)

        source_span_id = d.pop("sourceSpanId", UNSET)

        source_trace_id = d.pop("sourceTraceId", UNSET)

        new_item = cls(
            input_=input_,
            schema=schema,
            expected_output=expected_output,
            metadata=metadata,
            source_span_id=source_span_id,
            source_trace_id=source_trace_id,
        )

        return new_item
