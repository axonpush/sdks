from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JobAttemptDTO")


@_attrs_define
class JobAttemptDTO:
    """
    Attributes:
        duration_ms (float):
        event_id (str):
        result (str):
        started_at (str):
        reason (str | Unset):
        span_id (str | Unset):
        trace_id (str | Unset):
    """

    duration_ms: float
    event_id: str
    result: str
    started_at: str
    reason: str | Unset = UNSET
    span_id: str | Unset = UNSET
    trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        duration_ms = self.duration_ms

        event_id = self.event_id

        result = self.result

        started_at = self.started_at

        reason = self.reason

        span_id = self.span_id

        trace_id = self.trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "durationMs": duration_ms,
                "eventId": event_id,
                "result": result,
                "startedAt": started_at,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        duration_ms = d.pop("durationMs")

        event_id = d.pop("eventId")

        result = d.pop("result")

        started_at = d.pop("startedAt")

        reason = d.pop("reason", UNSET)

        span_id = d.pop("spanId", UNSET)

        trace_id = d.pop("traceId", UNSET)

        job_attempt_dto = cls(
            duration_ms=duration_ms,
            event_id=event_id,
            result=result,
            started_at=started_at,
            reason=reason,
            span_id=span_id,
            trace_id=trace_id,
        )

        return job_attempt_dto
