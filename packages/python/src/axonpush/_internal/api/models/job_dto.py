from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.job_dto_last_result import JobDTOLastResult
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.job_result_counts import JobResultCounts


T = TypeVar("T", bound="JobDTO")


@_attrs_define
class JobDTO:
    """
    Attributes:
        app_id (str):
        environment_id (str):
        failure_rate (float): failed runs / runs, 0..1
        failures_in_a_row (int): Runs that failed since the last one that succeeded or degraded, within the window.
            Skipped, waiting, cancelled and rejected runs neither count nor end the streak
        last_result (JobDTOLastResult):
        last_run_at (str): Start of the last attempt
        name (str):
        p_95_ms (float): 95th percentile duration of one attempt
        results (JobResultCounts):
        runs (int):
        service (str):
        failing_reason (str | Unset): Reason of the newest failed run in the current streak, which a later waiting,
            skipped or running run does not replace
        failing_since (str | Unset): Start of the last attempt of the first run in the current streak
        last_trace_id (str | Unset):
        reason (str | Unset): Reason of the last result; for a failure without one, its error type. Free text, unlike a
            code, needs content access
    """

    app_id: str
    environment_id: str
    failure_rate: float
    failures_in_a_row: int
    last_result: JobDTOLastResult
    last_run_at: str
    name: str
    p_95_ms: float
    results: JobResultCounts
    runs: int
    service: str
    failing_reason: str | Unset = UNSET
    failing_since: str | Unset = UNSET
    last_trace_id: str | Unset = UNSET
    reason: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.job_result_counts import JobResultCounts

        app_id = self.app_id

        environment_id = self.environment_id

        failure_rate = self.failure_rate

        failures_in_a_row = self.failures_in_a_row

        last_result = self.last_result.value

        last_run_at = self.last_run_at

        name = self.name

        p_95_ms = self.p_95_ms

        results = self.results.to_dict()

        runs = self.runs

        service = self.service

        failing_reason = self.failing_reason

        failing_since = self.failing_since

        last_trace_id = self.last_trace_id

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "environmentId": environment_id,
                "failureRate": failure_rate,
                "failuresInARow": failures_in_a_row,
                "lastResult": last_result,
                "lastRunAt": last_run_at,
                "name": name,
                "p95Ms": p_95_ms,
                "results": results,
                "runs": runs,
                "service": service,
            }
        )
        if failing_reason is not UNSET:
            field_dict["failingReason"] = failing_reason
        if failing_since is not UNSET:
            field_dict["failingSince"] = failing_since
        if last_trace_id is not UNSET:
            field_dict["lastTraceId"] = last_trace_id
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.job_result_counts import JobResultCounts

        d = dict(src_dict)
        app_id = d.pop("appId")

        environment_id = d.pop("environmentId")

        failure_rate = d.pop("failureRate")

        failures_in_a_row = d.pop("failuresInARow")

        last_result = JobDTOLastResult(d.pop("lastResult"))

        last_run_at = d.pop("lastRunAt")

        name = d.pop("name")

        p_95_ms = d.pop("p95Ms")

        results = JobResultCounts.from_dict(d.pop("results"))

        runs = d.pop("runs")

        service = d.pop("service")

        failing_reason = d.pop("failingReason", UNSET)

        failing_since = d.pop("failingSince", UNSET)

        last_trace_id = d.pop("lastTraceId", UNSET)

        reason = d.pop("reason", UNSET)

        job_dto = cls(
            app_id=app_id,
            environment_id=environment_id,
            failure_rate=failure_rate,
            failures_in_a_row=failures_in_a_row,
            last_result=last_result,
            last_run_at=last_run_at,
            name=name,
            p_95_ms=p_95_ms,
            results=results,
            runs=runs,
            service=service,
            failing_reason=failing_reason,
            failing_since=failing_since,
            last_trace_id=last_trace_id,
            reason=reason,
        )

        return job_dto
