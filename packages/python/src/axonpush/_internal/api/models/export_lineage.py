from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExportLineage")


@_attrs_define
class ExportLineage:
    """
    Attributes:
        record_id (str): The record's id in the data file
        source (str): What the record was built from, e.g. trace
        dataset_id (str | Unset): Set by runs from before exports read only traces
        item_id (str | Unset): Set by runs from before exports read only traces
        queue_id (str | Unset): Set by runs from before exports read only traces
        session_id (str | Unset):
        span_ids (list[str] | None | Unset): The source spans, root or selected span first
        trace_id (str | Unset): The source trace
    """

    record_id: str
    source: str
    dataset_id: str | Unset = UNSET
    item_id: str | Unset = UNSET
    queue_id: str | Unset = UNSET
    session_id: str | Unset = UNSET
    span_ids: list[str] | None | Unset = UNSET
    trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        record_id = self.record_id

        source = self.source

        dataset_id = self.dataset_id

        item_id = self.item_id

        queue_id = self.queue_id

        session_id = self.session_id

        span_ids: list[str] | None | Unset
        if isinstance(self.span_ids, Unset):
            span_ids = UNSET
        elif isinstance(self.span_ids, list):
            span_ids = self.span_ids

        else:
            span_ids = self.span_ids

        trace_id = self.trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "recordId": record_id,
                "source": source,
            }
        )
        if dataset_id is not UNSET:
            field_dict["datasetId"] = dataset_id
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if span_ids is not UNSET:
            field_dict["spanIds"] = span_ids
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        record_id = d.pop("recordId")

        source = d.pop("source")

        dataset_id = d.pop("datasetId", UNSET)

        item_id = d.pop("itemId", UNSET)

        queue_id = d.pop("queueId", UNSET)

        session_id = d.pop("sessionId", UNSET)

        def _parse_span_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                span_ids_type_0 = cast(list[str], data)

                return span_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        span_ids = _parse_span_ids(d.pop("spanIds", UNSET))

        trace_id = d.pop("traceId", UNSET)

        export_lineage = cls(
            record_id=record_id,
            source=source,
            dataset_id=dataset_id,
            item_id=item_id,
            queue_id=queue_id,
            session_id=session_id,
            span_ids=span_ids,
            trace_id=trace_id,
        )

        return export_lineage
