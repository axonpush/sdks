from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.no_data_dto import NoDataDTO
    from ..models.traffic_bucket import TrafficBucket


T = TypeVar("T", bound="Traffic")


@_attrs_define
class Traffic:
    """
    Attributes:
        bucket_ms (int):
        buckets (list[TrafficBucket] | None):
        cost_usd (float | None): Null when the cost is unknown, which is not zero
        failed (int):
        no_data (list[NoDataDTO] | None): Stretches in which nothing arrived: show them as no data, not as zero
        p_95_ms (float):
        rejected (int):
        requests (int):
    """

    bucket_ms: int
    buckets: list[TrafficBucket] | None
    cost_usd: float | None
    failed: int
    no_data: list[NoDataDTO] | None
    p_95_ms: float
    rejected: int
    requests: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.no_data_dto import NoDataDTO
        from ..models.traffic_bucket import TrafficBucket

        bucket_ms = self.bucket_ms

        buckets: list[dict[str, Any]] | None
        if isinstance(self.buckets, list):
            buckets = []
            for buckets_type_0_item_data in self.buckets:
                buckets_type_0_item = buckets_type_0_item_data.to_dict()
                buckets.append(buckets_type_0_item)

        else:
            buckets = self.buckets

        cost_usd: float | None
        cost_usd = self.cost_usd

        failed = self.failed

        no_data: list[dict[str, Any]] | None
        if isinstance(self.no_data, list):
            no_data = []
            for no_data_type_0_item_data in self.no_data:
                no_data_type_0_item = no_data_type_0_item_data.to_dict()
                no_data.append(no_data_type_0_item)

        else:
            no_data = self.no_data

        p_95_ms = self.p_95_ms

        rejected = self.rejected

        requests = self.requests

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucketMs": bucket_ms,
                "buckets": buckets,
                "costUsd": cost_usd,
                "failed": failed,
                "noData": no_data,
                "p95Ms": p_95_ms,
                "rejected": rejected,
                "requests": requests,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.no_data_dto import NoDataDTO
        from ..models.traffic_bucket import TrafficBucket

        d = dict(src_dict)
        bucket_ms = d.pop("bucketMs")

        def _parse_buckets(data: object) -> list[TrafficBucket] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                buckets_type_0 = []
                _buckets_type_0 = data
                for buckets_type_0_item_data in _buckets_type_0:
                    buckets_type_0_item = TrafficBucket.from_dict(
                        buckets_type_0_item_data
                    )

                    buckets_type_0.append(buckets_type_0_item)

                return buckets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TrafficBucket] | None, data)

        buckets = _parse_buckets(d.pop("buckets"))

        def _parse_cost_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cost_usd = _parse_cost_usd(d.pop("costUsd"))

        failed = d.pop("failed")

        def _parse_no_data(data: object) -> list[NoDataDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                no_data_type_0 = []
                _no_data_type_0 = data
                for no_data_type_0_item_data in _no_data_type_0:
                    no_data_type_0_item = NoDataDTO.from_dict(no_data_type_0_item_data)

                    no_data_type_0.append(no_data_type_0_item)

                return no_data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NoDataDTO] | None, data)

        no_data = _parse_no_data(d.pop("noData"))

        p_95_ms = d.pop("p95Ms")

        rejected = d.pop("rejected")

        requests = d.pop("requests")

        traffic = cls(
            bucket_ms=bucket_ms,
            buckets=buckets,
            cost_usd=cost_usd,
            failed=failed,
            no_data=no_data,
            p_95_ms=p_95_ms,
            rejected=rejected,
            requests=requests,
        )

        return traffic
