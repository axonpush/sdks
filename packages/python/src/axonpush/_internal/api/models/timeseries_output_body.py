from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.no_data_dto import NoDataDTO
    from ..models.timeseries_point_dto import TimeseriesPointDTO


T = TypeVar("T", bound="TimeseriesOutputBody")


@_attrs_define
class TimeseriesOutputBody:
    """
    Attributes:
        bucket (str):
        no_data (list[NoDataDTO] | None): Stretches of the window in which nothing arrived. Points inside them are
            missing, not zero.
        points (list[TimeseriesPointDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    bucket: str
    no_data: list[NoDataDTO] | None
    points: list[TimeseriesPointDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.no_data_dto import NoDataDTO
        from ..models.timeseries_point_dto import TimeseriesPointDTO

        bucket = self.bucket

        no_data: list[dict[str, Any]] | None
        if isinstance(self.no_data, list):
            no_data = []
            for no_data_type_0_item_data in self.no_data:
                no_data_type_0_item = no_data_type_0_item_data.to_dict()
                no_data.append(no_data_type_0_item)

        else:
            no_data = self.no_data

        points: list[dict[str, Any]] | None
        if isinstance(self.points, list):
            points = []
            for points_type_0_item_data in self.points:
                points_type_0_item = points_type_0_item_data.to_dict()
                points.append(points_type_0_item)

        else:
            points = self.points

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucket": bucket,
                "noData": no_data,
                "points": points,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.no_data_dto import NoDataDTO
        from ..models.timeseries_point_dto import TimeseriesPointDTO

        d = dict(src_dict)
        bucket = d.pop("bucket")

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

        def _parse_points(data: object) -> list[TimeseriesPointDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                points_type_0 = []
                _points_type_0 = data
                for points_type_0_item_data in _points_type_0:
                    points_type_0_item = TimeseriesPointDTO.from_dict(
                        points_type_0_item_data
                    )

                    points_type_0.append(points_type_0_item)

                return points_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TimeseriesPointDTO] | None, data)

        points = _parse_points(d.pop("points"))

        schema = d.pop("$schema", UNSET)

        timeseries_output_body = cls(
            bucket=bucket,
            no_data=no_data,
            points=points,
            schema=schema,
        )

        return timeseries_output_body
