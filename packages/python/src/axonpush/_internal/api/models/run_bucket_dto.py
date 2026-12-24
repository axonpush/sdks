from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RunBucketDTO")


@_attrs_define
class RunBucketDTO:
    """
    Attributes:
        cost_per_run (float | None): Null when the cost is unknown
        cost_usd (float | None): Null when no run reported or priced a cost
        failed (int):
        failure_rate (float): failed / runs, 0..1
        p_50_ms (float):
        p_95_ms (float):
        refusal_rate (float): rejected / runs, 0..1
        rejected (int): Runs where an agent, model or tool refused; refused HTTP requests are not included
        runs (int):
        start (str):
        tokens (int):
    """

    cost_per_run: float | None
    cost_usd: float | None
    failed: int
    failure_rate: float
    p_50_ms: float
    p_95_ms: float
    refusal_rate: float
    rejected: int
    runs: int
    start: str
    tokens: int

    def to_dict(self) -> dict[str, Any]:
        cost_per_run: float | None
        cost_per_run = self.cost_per_run

        cost_usd: float | None
        cost_usd = self.cost_usd

        failed = self.failed

        failure_rate = self.failure_rate

        p_50_ms = self.p_50_ms

        p_95_ms = self.p_95_ms

        refusal_rate = self.refusal_rate

        rejected = self.rejected

        runs = self.runs

        start = self.start

        tokens = self.tokens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costPerRun": cost_per_run,
                "costUsd": cost_usd,
                "failed": failed,
                "failureRate": failure_rate,
                "p50Ms": p_50_ms,
                "p95Ms": p_95_ms,
                "refusalRate": refusal_rate,
                "rejected": rejected,
                "runs": runs,
                "start": start,
                "tokens": tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cost_per_run(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cost_per_run = _parse_cost_per_run(d.pop("costPerRun"))

        def _parse_cost_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cost_usd = _parse_cost_usd(d.pop("costUsd"))

        failed = d.pop("failed")

        failure_rate = d.pop("failureRate")

        p_50_ms = d.pop("p50Ms")

        p_95_ms = d.pop("p95Ms")

        refusal_rate = d.pop("refusalRate")

        rejected = d.pop("rejected")

        runs = d.pop("runs")

        start = d.pop("start")

        tokens = d.pop("tokens")

        run_bucket_dto = cls(
            cost_per_run=cost_per_run,
            cost_usd=cost_usd,
            failed=failed,
            failure_rate=failure_rate,
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            refusal_rate=refusal_rate,
            rejected=rejected,
            runs=runs,
            start=start,
            tokens=tokens,
        )

        return run_bucket_dto
