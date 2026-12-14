from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_trace_output_body_category import GetTraceOutputBodyCategory
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_dto import EventDTO


T = TypeVar("T", bound="GetTraceOutputBody")


@_attrs_define
class GetTraceOutputBody:
    """
    Attributes:
        has_more (bool):
        spans (list[EventDTO] | None):
        trace_id (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        archived (bool | Unset): true when the spans were read from the archive (traces.getArchived)
        category (GetTraceOutputBodyCategory | Unset): Classification of the spans on this page: agent when any is agent
            work
        log_count (int | Unset): Log records (including captured errors) in the whole trace. Absent for archived traces
        next_cursor (str | Unset):
        span_count (int | Unset): Spans (steps) in the whole trace, across every page; log records, error events and
            feedback are not counted. Absent for archived traces
    """

    has_more: bool
    spans: list[EventDTO] | None
    trace_id: str
    schema: str | Unset = UNSET
    archived: bool | Unset = UNSET
    category: GetTraceOutputBodyCategory | Unset = UNSET
    log_count: int | Unset = UNSET
    next_cursor: str | Unset = UNSET
    span_count: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.event_dto import EventDTO

        has_more = self.has_more

        spans: list[dict[str, Any]] | None
        if isinstance(self.spans, list):
            spans = []
            for spans_type_0_item_data in self.spans:
                spans_type_0_item = spans_type_0_item_data.to_dict()
                spans.append(spans_type_0_item)

        else:
            spans = self.spans

        trace_id = self.trace_id

        schema = self.schema

        archived = self.archived

        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.value

        log_count = self.log_count

        next_cursor = self.next_cursor

        span_count = self.span_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hasMore": has_more,
                "spans": spans,
                "traceId": trace_id,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if archived is not UNSET:
            field_dict["archived"] = archived
        if category is not UNSET:
            field_dict["category"] = category
        if log_count is not UNSET:
            field_dict["logCount"] = log_count
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if span_count is not UNSET:
            field_dict["spanCount"] = span_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_dto import EventDTO

        d = dict(src_dict)
        has_more = d.pop("hasMore")

        def _parse_spans(data: object) -> list[EventDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                spans_type_0 = []
                _spans_type_0 = data
                for spans_type_0_item_data in _spans_type_0:
                    spans_type_0_item = EventDTO.from_dict(spans_type_0_item_data)

                    spans_type_0.append(spans_type_0_item)

                return spans_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EventDTO] | None, data)

        spans = _parse_spans(d.pop("spans"))

        trace_id = d.pop("traceId")

        schema = d.pop("$schema", UNSET)

        archived = d.pop("archived", UNSET)

        _category = d.pop("category", UNSET)
        category: GetTraceOutputBodyCategory | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = GetTraceOutputBodyCategory(_category)

        log_count = d.pop("logCount", UNSET)

        next_cursor = d.pop("nextCursor", UNSET)

        span_count = d.pop("spanCount", UNSET)

        get_trace_output_body = cls(
            has_more=has_more,
            spans=spans,
            trace_id=trace_id,
            schema=schema,
            archived=archived,
            category=category,
            log_count=log_count,
            next_cursor=next_cursor,
            span_count=span_count,
        )

        return get_trace_output_body
