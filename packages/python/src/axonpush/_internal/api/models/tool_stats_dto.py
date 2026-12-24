from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ToolStatsDTO")


@_attrs_define
class ToolStatsDTO:
    """
    Attributes:
        calls (int):
        failure_rate (float): failures / calls, 0..1
        failures (int):
        p_50_ms (float):
        p_95_ms (float):
        rejected (int): Calls the tool refused; refused HTTP requests are not included
        tool (str):
        trend (list[int] | None): Failures per bucket, oldest first
        last_error (str | Unset):
        last_error_at (str | Unset):
        last_error_trace_id (str | Unset):
    """

    calls: int
    failure_rate: float
    failures: int
    p_50_ms: float
    p_95_ms: float
    rejected: int
    tool: str
    trend: list[int] | None
    last_error: str | Unset = UNSET
    last_error_at: str | Unset = UNSET
    last_error_trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        calls = self.calls

        failure_rate = self.failure_rate

        failures = self.failures

        p_50_ms = self.p_50_ms

        p_95_ms = self.p_95_ms

        rejected = self.rejected

        tool = self.tool

        trend: list[int] | None
        if isinstance(self.trend, list):
            trend = self.trend

        else:
            trend = self.trend

        last_error = self.last_error

        last_error_at = self.last_error_at

        last_error_trace_id = self.last_error_trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calls": calls,
                "failureRate": failure_rate,
                "failures": failures,
                "p50Ms": p_50_ms,
                "p95Ms": p_95_ms,
                "rejected": rejected,
                "tool": tool,
                "trend": trend,
            }
        )
        if last_error is not UNSET:
            field_dict["lastError"] = last_error
        if last_error_at is not UNSET:
            field_dict["lastErrorAt"] = last_error_at
        if last_error_trace_id is not UNSET:
            field_dict["lastErrorTraceId"] = last_error_trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        calls = d.pop("calls")

        failure_rate = d.pop("failureRate")

        failures = d.pop("failures")

        p_50_ms = d.pop("p50Ms")

        p_95_ms = d.pop("p95Ms")

        rejected = d.pop("rejected")

        tool = d.pop("tool")

        def _parse_trend(data: object) -> list[int] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                trend_type_0 = cast(list[int], data)

                return trend_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None, data)

        trend = _parse_trend(d.pop("trend"))

        last_error = d.pop("lastError", UNSET)

        last_error_at = d.pop("lastErrorAt", UNSET)

        last_error_trace_id = d.pop("lastErrorTraceId", UNSET)

        tool_stats_dto = cls(
            calls=calls,
            failure_rate=failure_rate,
            failures=failures,
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            rejected=rejected,
            tool=tool,
            trend=trend,
            last_error=last_error,
            last_error_at=last_error_at,
            last_error_trace_id=last_error_trace_id,
        )

        return tool_stats_dto
