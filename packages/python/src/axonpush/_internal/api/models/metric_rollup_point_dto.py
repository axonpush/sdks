from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MetricRollupPointDTO")


@_attrs_define
class MetricRollupPointDTO:
    """
    Attributes:
        bucket (str):
        count (float):
        sum_ (float):
        max_ (float | Unset):
        mean (float | Unset):
        min_ (float | Unset):
        p50 (float | Unset):
        p95 (float | Unset):
    """

    bucket: str
    count: float
    sum_: float
    max_: float | Unset = UNSET
    mean: float | Unset = UNSET
    min_: float | Unset = UNSET
    p50: float | Unset = UNSET
    p95: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        count = self.count

        sum_ = self.sum_

        max_ = self.max_

        mean = self.mean

        min_ = self.min_

        p50 = self.p50

        p95 = self.p95

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucket": bucket,
                "count": count,
                "sum": sum_,
            }
        )
        if max_ is not UNSET:
            field_dict["max"] = max_
        if mean is not UNSET:
            field_dict["mean"] = mean
        if min_ is not UNSET:
            field_dict["min"] = min_
        if p50 is not UNSET:
            field_dict["p50"] = p50
        if p95 is not UNSET:
            field_dict["p95"] = p95

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bucket = d.pop("bucket")

        count = d.pop("count")

        sum_ = d.pop("sum")

        max_ = d.pop("max", UNSET)

        mean = d.pop("mean", UNSET)

        min_ = d.pop("min", UNSET)

        p50 = d.pop("p50", UNSET)

        p95 = d.pop("p95", UNSET)

        metric_rollup_point_dto = cls(
            bucket=bucket,
            count=count,
            sum_=sum_,
            max_=max_,
            mean=mean,
            min_=min_,
            p50=p50,
            p95=p95,
        )

        return metric_rollup_point_dto
