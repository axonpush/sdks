from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_rollup_series_dto import MetricRollupSeriesDTO


T = TypeVar("T", bound="MetricRollupDTO")


@_attrs_define
class MetricRollupDTO:
    """
    Attributes:
        interval (str):
        name (str):
        series (list[MetricRollupSeriesDTO] | None):
        type_ (str): counter | gauge | distribution
        unit (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        group_by (str | Unset):
        truncated (bool | Unset): true when the window held more samples than one rollup reads
    """

    interval: str
    name: str
    series: list[MetricRollupSeriesDTO] | None
    type_: str
    unit: str
    schema: str | Unset = UNSET
    group_by: str | Unset = UNSET
    truncated: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.metric_rollup_series_dto import MetricRollupSeriesDTO

        interval = self.interval

        name = self.name

        series: list[dict[str, Any]] | None
        if isinstance(self.series, list):
            series = []
            for series_type_0_item_data in self.series:
                series_type_0_item = series_type_0_item_data.to_dict()
                series.append(series_type_0_item)

        else:
            series = self.series

        type_ = self.type_

        unit = self.unit

        schema = self.schema

        group_by = self.group_by

        truncated = self.truncated

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "interval": interval,
                "name": name,
                "series": series,
                "type": type_,
                "unit": unit,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_rollup_series_dto import MetricRollupSeriesDTO

        d = dict(src_dict)
        interval = d.pop("interval")

        name = d.pop("name")

        def _parse_series(data: object) -> list[MetricRollupSeriesDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in _series_type_0:
                    series_type_0_item = MetricRollupSeriesDTO.from_dict(
                        series_type_0_item_data
                    )

                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MetricRollupSeriesDTO] | None, data)

        series = _parse_series(d.pop("series"))

        type_ = d.pop("type")

        unit = d.pop("unit")

        schema = d.pop("$schema", UNSET)

        group_by = d.pop("groupBy", UNSET)

        truncated = d.pop("truncated", UNSET)

        metric_rollup_dto = cls(
            interval=interval,
            name=name,
            series=series,
            type_=type_,
            unit=unit,
            schema=schema,
            group_by=group_by,
            truncated=truncated,
        )

        return metric_rollup_dto
