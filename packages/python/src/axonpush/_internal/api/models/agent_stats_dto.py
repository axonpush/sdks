from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.latency_point_dto import LatencyPointDTO


T = TypeVar("T", bound="AgentStatsDTO")


@_attrs_define
class AgentStatsDTO:
    """
    Attributes:
        agent (str):
        cost_per_run (float | None): Null when the cost is unknown
        cost_usd (float | None): Null when no run reported or priced a cost
        failed (int):
        failure_rate (float): failed / runs, 0..1
        last_seen (str):
        p_50_ms (float):
        p_95_ms (float):
        points (list[LatencyPointDTO] | None):
        refusal_rate (float): rejected / runs, 0..1
        rejected (int): Runs where an agent, model or tool refused; refused HTTP requests are not included
        runs (int):
        tokens (int):
    """

    agent: str
    cost_per_run: float | None
    cost_usd: float | None
    failed: int
    failure_rate: float
    last_seen: str
    p_50_ms: float
    p_95_ms: float
    points: list[LatencyPointDTO] | None
    refusal_rate: float
    rejected: int
    runs: int
    tokens: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.latency_point_dto import LatencyPointDTO

        agent = self.agent

        cost_per_run: float | None
        cost_per_run = self.cost_per_run

        cost_usd: float | None
        cost_usd = self.cost_usd

        failed = self.failed

        failure_rate = self.failure_rate

        last_seen = self.last_seen

        p_50_ms = self.p_50_ms

        p_95_ms = self.p_95_ms

        points: list[dict[str, Any]] | None
        if isinstance(self.points, list):
            points = []
            for points_type_0_item_data in self.points:
                points_type_0_item = points_type_0_item_data.to_dict()
                points.append(points_type_0_item)

        else:
            points = self.points

        refusal_rate = self.refusal_rate

        rejected = self.rejected

        runs = self.runs

        tokens = self.tokens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
                "costPerRun": cost_per_run,
                "costUsd": cost_usd,
                "failed": failed,
                "failureRate": failure_rate,
                "lastSeen": last_seen,
                "p50Ms": p_50_ms,
                "p95Ms": p_95_ms,
                "points": points,
                "refusalRate": refusal_rate,
                "rejected": rejected,
                "runs": runs,
                "tokens": tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.latency_point_dto import LatencyPointDTO

        d = dict(src_dict)
        agent = d.pop("agent")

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

        last_seen = d.pop("lastSeen")

        p_50_ms = d.pop("p50Ms")

        p_95_ms = d.pop("p95Ms")

        def _parse_points(data: object) -> list[LatencyPointDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                points_type_0 = []
                _points_type_0 = data
                for points_type_0_item_data in _points_type_0:
                    points_type_0_item = LatencyPointDTO.from_dict(
                        points_type_0_item_data
                    )

                    points_type_0.append(points_type_0_item)

                return points_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LatencyPointDTO] | None, data)

        points = _parse_points(d.pop("points"))

        refusal_rate = d.pop("refusalRate")

        rejected = d.pop("rejected")

        runs = d.pop("runs")

        tokens = d.pop("tokens")

        agent_stats_dto = cls(
            agent=agent,
            cost_per_run=cost_per_run,
            cost_usd=cost_usd,
            failed=failed,
            failure_rate=failure_rate,
            last_seen=last_seen,
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            points=points,
            refusal_rate=refusal_rate,
            rejected=rejected,
            runs=runs,
            tokens=tokens,
        )

        return agent_stats_dto
