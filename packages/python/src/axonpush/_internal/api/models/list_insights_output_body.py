from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.insight_counts_dto import InsightCountsDTO
    from ..models.insight_dto import InsightDTO


T = TypeVar("T", bound="ListInsightsOutputBody")


@_attrs_define
class ListInsightsOutputBody:
    """
    Attributes:
        counts (InsightCountsDTO):
        data (list[InsightDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        checked_at (datetime.datetime | Unset): When insights were last checked
    """

    counts: InsightCountsDTO
    data: list[InsightDTO] | None
    schema: str | Unset = UNSET
    checked_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.insight_counts_dto import InsightCountsDTO
        from ..models.insight_dto import InsightDTO

        counts = self.counts.to_dict()

        data: list[dict[str, Any]] | None
        if isinstance(self.data, list):
            data = []
            for data_type_0_item_data in self.data:
                data_type_0_item = data_type_0_item_data.to_dict()
                data.append(data_type_0_item)

        else:
            data = self.data

        schema = self.schema

        checked_at: str | Unset = UNSET
        if not isinstance(self.checked_at, Unset):
            checked_at = self.checked_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "counts": counts,
                "data": data,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if checked_at is not UNSET:
            field_dict["checkedAt"] = checked_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight_counts_dto import InsightCountsDTO
        from ..models.insight_dto import InsightDTO

        d = dict(src_dict)
        counts = InsightCountsDTO.from_dict(d.pop("counts"))

        def _parse_data(data: object) -> list[InsightDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                data_type_0 = []
                _data_type_0 = data
                for data_type_0_item_data in _data_type_0:
                    data_type_0_item = InsightDTO.from_dict(data_type_0_item_data)

                    data_type_0.append(data_type_0_item)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[InsightDTO] | None, data)

        data = _parse_data(d.pop("data"))

        schema = d.pop("$schema", UNSET)

        _checked_at = d.pop("checkedAt", UNSET)
        checked_at: datetime.datetime | Unset
        if isinstance(_checked_at, Unset):
            checked_at = UNSET
        else:
            checked_at = isoparse(_checked_at)

        list_insights_output_body = cls(
            counts=counts,
            data=data,
            schema=schema,
            checked_at=checked_at,
        )

        return list_insights_output_body
