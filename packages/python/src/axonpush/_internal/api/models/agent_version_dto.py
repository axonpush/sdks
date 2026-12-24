from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentVersionDTO")


@_attrs_define
class AgentVersionDTO:
    """
    Attributes:
        cost_per_run (float | None): Null when the cost is unknown
        cost_usd (float | None): Null when no run reported or priced a cost
        failed (int):
        failure_rate (float): failed / runs, 0..1
        first_seen (str):
        last_seen (str):
        models (list[str] | None):
        p_50_ms (float):
        p_95_ms (float):
        refusal_rate (float): rejected / runs, 0..1
        rejected (int): Runs where an agent, model or tool refused; refused HTTP requests are not included
        runs (int):
        tokens (int):
        tools (list[str] | None):
        version (str):
    """

    cost_per_run: float | None
    cost_usd: float | None
    failed: int
    failure_rate: float
    first_seen: str
    last_seen: str
    models: list[str] | None
    p_50_ms: float
    p_95_ms: float
    refusal_rate: float
    rejected: int
    runs: int
    tokens: int
    tools: list[str] | None
    version: str

    def to_dict(self) -> dict[str, Any]:
        cost_per_run: float | None
        cost_per_run = self.cost_per_run

        cost_usd: float | None
        cost_usd = self.cost_usd

        failed = self.failed

        failure_rate = self.failure_rate

        first_seen = self.first_seen

        last_seen = self.last_seen

        models: list[str] | None
        if isinstance(self.models, list):
            models = self.models

        else:
            models = self.models

        p_50_ms = self.p_50_ms

        p_95_ms = self.p_95_ms

        refusal_rate = self.refusal_rate

        rejected = self.rejected

        runs = self.runs

        tokens = self.tokens

        tools: list[str] | None
        if isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costPerRun": cost_per_run,
                "costUsd": cost_usd,
                "failed": failed,
                "failureRate": failure_rate,
                "firstSeen": first_seen,
                "lastSeen": last_seen,
                "models": models,
                "p50Ms": p_50_ms,
                "p95Ms": p_95_ms,
                "refusalRate": refusal_rate,
                "rejected": rejected,
                "runs": runs,
                "tokens": tokens,
                "tools": tools,
                "version": version,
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

        first_seen = d.pop("firstSeen")

        last_seen = d.pop("lastSeen")

        def _parse_models(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = cast(list[str], data)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        models = _parse_models(d.pop("models"))

        p_50_ms = d.pop("p50Ms")

        p_95_ms = d.pop("p95Ms")

        refusal_rate = d.pop("refusalRate")

        rejected = d.pop("rejected")

        runs = d.pop("runs")

        tokens = d.pop("tokens")

        def _parse_tools(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = cast(list[str], data)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        tools = _parse_tools(d.pop("tools"))

        version = d.pop("version")

        agent_version_dto = cls(
            cost_per_run=cost_per_run,
            cost_usd=cost_usd,
            failed=failed,
            failure_rate=failure_rate,
            first_seen=first_seen,
            last_seen=last_seen,
            models=models,
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            refusal_rate=refusal_rate,
            rejected=rejected,
            runs=runs,
            tokens=tokens,
            tools=tools,
            version=version,
        )

        return agent_version_dto
