from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.no_data_dto import NoDataDTO
    from ..models.trace_histogram_bucket_dto import TraceHistogramBucketDTO
    from ..models.trace_totals_dto import TraceTotalsDTO


T = TypeVar("T", bound="TraceHistogramOutputBody")


@_attrs_define
class TraceHistogramOutputBody:
    """
    Attributes:
        bucket_ms (int):
        buckets (list[TraceHistogramBucketDTO] | None):
        no_data (list[NoDataDTO] | None): Stretches in which the app and environment sent nothing, so an empty bucket
            there means no data and not zero traces. Empty when the read covers several apps or environments, or only some
            traces
        totals (TraceTotalsDTO):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    bucket_ms: int
    buckets: list[TraceHistogramBucketDTO] | None
    no_data: list[NoDataDTO] | None
    totals: TraceTotalsDTO
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.no_data_dto import NoDataDTO
        from ..models.trace_histogram_bucket_dto import TraceHistogramBucketDTO
        from ..models.trace_totals_dto import TraceTotalsDTO

        bucket_ms = self.bucket_ms

        buckets: list[dict[str, Any]] | None
        if isinstance(self.buckets, list):
            buckets = []
            for buckets_type_0_item_data in self.buckets:
                buckets_type_0_item = buckets_type_0_item_data.to_dict()
                buckets.append(buckets_type_0_item)

        else:
            buckets = self.buckets

        no_data: list[dict[str, Any]] | None
        if isinstance(self.no_data, list):
            no_data = []
            for no_data_type_0_item_data in self.no_data:
                no_data_type_0_item = no_data_type_0_item_data.to_dict()
                no_data.append(no_data_type_0_item)

        else:
            no_data = self.no_data

        totals = self.totals.to_dict()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucketMs": bucket_ms,
                "buckets": buckets,
                "noData": no_data,
                "totals": totals,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.no_data_dto import NoDataDTO
        from ..models.trace_histogram_bucket_dto import TraceHistogramBucketDTO
        from ..models.trace_totals_dto import TraceTotalsDTO

        d = dict(src_dict)
        bucket_ms = d.pop("bucketMs")

        def _parse_buckets(data: object) -> list[TraceHistogramBucketDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                buckets_type_0 = []
                _buckets_type_0 = data
                for buckets_type_0_item_data in _buckets_type_0:
                    buckets_type_0_item = TraceHistogramBucketDTO.from_dict(
                        buckets_type_0_item_data
                    )

                    buckets_type_0.append(buckets_type_0_item)

                return buckets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TraceHistogramBucketDTO] | None, data)

        buckets = _parse_buckets(d.pop("buckets"))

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

        totals = TraceTotalsDTO.from_dict(d.pop("totals"))

        schema = d.pop("$schema", UNSET)

        trace_histogram_output_body = cls(
            bucket_ms=bucket_ms,
            buckets=buckets,
            no_data=no_data,
            totals=totals,
            schema=schema,
        )

        return trace_histogram_output_body
