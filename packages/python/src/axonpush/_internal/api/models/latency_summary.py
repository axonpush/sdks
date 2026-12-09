from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LatencySummary")


@_attrs_define
class LatencySummary:
    """
    Attributes:
        mean (float):
        p50 (float):
        p95 (float):
    """

    mean: float
    p50: float
    p95: float

    def to_dict(self) -> dict[str, Any]:
        mean = self.mean

        p50 = self.p50

        p95 = self.p95

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mean": mean,
                "p50": p50,
                "p95": p95,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mean = d.pop("mean")

        p50 = d.pop("p50")

        p95 = d.pop("p95")

        latency_summary = cls(
            mean=mean,
            p50=p50,
            p95=p95,
        )

        return latency_summary
