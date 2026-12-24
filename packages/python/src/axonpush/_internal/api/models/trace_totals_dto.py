from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceTotalsDTO")


@_attrs_define
class TraceTotalsDTO:
    """
    Attributes:
        cost_usd (float | None): Null when no trace reported or priced a cost
        failed (int):
        ok (int):
        p_95_ms (float):
        rejected (int):
        traces (int):
    """

    cost_usd: float | None
    failed: int
    ok: int
    p_95_ms: float
    rejected: int
    traces: int

    def to_dict(self) -> dict[str, Any]:
        cost_usd: float | None
        cost_usd = self.cost_usd

        failed = self.failed

        ok = self.ok

        p_95_ms = self.p_95_ms

        rejected = self.rejected

        traces = self.traces

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costUsd": cost_usd,
                "failed": failed,
                "ok": ok,
                "p95Ms": p_95_ms,
                "rejected": rejected,
                "traces": traces,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cost_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cost_usd = _parse_cost_usd(d.pop("costUsd"))

        failed = d.pop("failed")

        ok = d.pop("ok")

        p_95_ms = d.pop("p95Ms")

        rejected = d.pop("rejected")

        traces = d.pop("traces")

        trace_totals_dto = cls(
            cost_usd=cost_usd,
            failed=failed,
            ok=ok,
            p_95_ms=p_95_ms,
            rejected=rejected,
            traces=traces,
        )

        return trace_totals_dto
