from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recorded_output import RecordedOutput
    from ..models.replay_request import ReplayRequest


T = TypeVar("T", bound="ReplaySource")


@_attrs_define
class ReplaySource:
    """
    Attributes:
        event_id (str):
        original (RecordedOutput):
        replayable (bool):
        request (ReplayRequest):
        span_id (str):
        trace_id (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        provider (str | Unset): The provider the span recorded, such as anthropic or openai
        reason (str | Unset): Why the step cannot be replayed, when replayable is false
    """

    event_id: str
    original: RecordedOutput
    replayable: bool
    request: ReplayRequest
    span_id: str
    trace_id: str
    schema: str | Unset = UNSET
    provider: str | Unset = UNSET
    reason: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.recorded_output import RecordedOutput
        from ..models.replay_request import ReplayRequest

        event_id = self.event_id

        original = self.original.to_dict()

        replayable = self.replayable

        request = self.request.to_dict()

        span_id = self.span_id

        trace_id = self.trace_id

        schema = self.schema

        provider = self.provider

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "eventId": event_id,
                "original": original,
                "replayable": replayable,
                "request": request,
                "spanId": span_id,
                "traceId": trace_id,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if provider is not UNSET:
            field_dict["provider"] = provider
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recorded_output import RecordedOutput
        from ..models.replay_request import ReplayRequest

        d = dict(src_dict)
        event_id = d.pop("eventId")

        original = RecordedOutput.from_dict(d.pop("original"))

        replayable = d.pop("replayable")

        request = ReplayRequest.from_dict(d.pop("request"))

        span_id = d.pop("spanId")

        trace_id = d.pop("traceId")

        schema = d.pop("$schema", UNSET)

        provider = d.pop("provider", UNSET)

        reason = d.pop("reason", UNSET)

        replay_source = cls(
            event_id=event_id,
            original=original,
            replayable=replayable,
            request=request,
            span_id=span_id,
            trace_id=trace_id,
            schema=schema,
            provider=provider,
            reason=reason,
        )

        return replay_source
