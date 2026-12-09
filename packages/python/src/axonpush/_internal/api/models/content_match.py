from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContentMatch")


@_attrs_define
class ContentMatch:
    """
    Attributes:
        event_id (str):
        kind (str): message, content or log_body
        name (str):
        occurred_at (str):
        snippet (str): Text around the first match; personal data is masked for readers without content:read-pii
        span_id (str):
        trace_id (str):
        masked (bool | Unset): Personal data in the snippet was masked
        model (str | Unset):
        tool_name (str | Unset):
    """

    event_id: str
    kind: str
    name: str
    occurred_at: str
    snippet: str
    span_id: str
    trace_id: str
    masked: bool | Unset = UNSET
    model: str | Unset = UNSET
    tool_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        event_id = self.event_id

        kind = self.kind

        name = self.name

        occurred_at = self.occurred_at

        snippet = self.snippet

        span_id = self.span_id

        trace_id = self.trace_id

        masked = self.masked

        model = self.model

        tool_name = self.tool_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "eventId": event_id,
                "kind": kind,
                "name": name,
                "occurredAt": occurred_at,
                "snippet": snippet,
                "spanId": span_id,
                "traceId": trace_id,
            }
        )
        if masked is not UNSET:
            field_dict["masked"] = masked
        if model is not UNSET:
            field_dict["model"] = model
        if tool_name is not UNSET:
            field_dict["toolName"] = tool_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        event_id = d.pop("eventId")

        kind = d.pop("kind")

        name = d.pop("name")

        occurred_at = d.pop("occurredAt")

        snippet = d.pop("snippet")

        span_id = d.pop("spanId")

        trace_id = d.pop("traceId")

        masked = d.pop("masked", UNSET)

        model = d.pop("model", UNSET)

        tool_name = d.pop("toolName", UNSET)

        content_match = cls(
            event_id=event_id,
            kind=kind,
            name=name,
            occurred_at=occurred_at,
            snippet=snippet,
            span_id=span_id,
            trace_id=trace_id,
            masked=masked,
            model=model,
            tool_name=tool_name,
        )

        return content_match
