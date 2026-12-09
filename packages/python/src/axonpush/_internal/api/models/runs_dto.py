from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.run_bucket_dto import RunBucketDTO
    from ..models.run_stats_dto import RunStatsDTO


T = TypeVar("T", bound="RunsDTO")


@_attrs_define
class RunsDTO:
    """
    Attributes:
        bucket_ms (int):
        buckets (list[RunBucketDTO] | None):
        totals (RunStatsDTO):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    bucket_ms: int
    buckets: list[RunBucketDTO] | None
    totals: RunStatsDTO
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.run_bucket_dto import RunBucketDTO
        from ..models.run_stats_dto import RunStatsDTO

        bucket_ms = self.bucket_ms

        buckets: list[dict[str, Any]] | None
        if isinstance(self.buckets, list):
            buckets = []
            for buckets_type_0_item_data in self.buckets:
                buckets_type_0_item = buckets_type_0_item_data.to_dict()
                buckets.append(buckets_type_0_item)

        else:
            buckets = self.buckets

        totals = self.totals.to_dict()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucketMs": bucket_ms,
                "buckets": buckets,
                "totals": totals,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_bucket_dto import RunBucketDTO
        from ..models.run_stats_dto import RunStatsDTO

        d = dict(src_dict)
        bucket_ms = d.pop("bucketMs")

        def _parse_buckets(data: object) -> list[RunBucketDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                buckets_type_0 = []
                _buckets_type_0 = data
                for buckets_type_0_item_data in _buckets_type_0:
                    buckets_type_0_item = RunBucketDTO.from_dict(
                        buckets_type_0_item_data
                    )

                    buckets_type_0.append(buckets_type_0_item)

                return buckets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RunBucketDTO] | None, data)

        buckets = _parse_buckets(d.pop("buckets"))

        totals = RunStatsDTO.from_dict(d.pop("totals"))

        schema = d.pop("$schema", UNSET)

        runs_dto = cls(
            bucket_ms=bucket_ms,
            buckets=buckets,
            totals=totals,
            schema=schema,
        )

        return runs_dto
