from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LatencyPointDTO")


@_attrs_define
class LatencyPointDTO:
    """
    Attributes:
        p_50_ms (float):
        p_95_ms (float):
        runs (int):
        start (str):
    """

    p_50_ms: float
    p_95_ms: float
    runs: int
    start: str

    def to_dict(self) -> dict[str, Any]:
        p_50_ms = self.p_50_ms

        p_95_ms = self.p_95_ms

        runs = self.runs

        start = self.start

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "p50Ms": p_50_ms,
                "p95Ms": p_95_ms,
                "runs": runs,
                "start": start,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        p_50_ms = d.pop("p50Ms")

        p_95_ms = d.pop("p95Ms")

        runs = d.pop("runs")

        start = d.pop("start")

        latency_point_dto = cls(
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            runs=runs,
            start=start,
        )

        return latency_point_dto
