from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_destination_dto import DatasetExportDestinationDTO


T = TypeVar("T", bound="DestinationsOutputBody")


@_attrs_define
class DestinationsOutputBody:
    """
    Attributes:
        available (bool): False when this server cannot seal credentials
        destinations (list[DatasetExportDestinationDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    available: bool
    destinations: list[DatasetExportDestinationDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_destination_dto import DatasetExportDestinationDTO

        available = self.available

        destinations: list[dict[str, Any]] | None
        if isinstance(self.destinations, list):
            destinations = []
            for destinations_type_0_item_data in self.destinations:
                destinations_type_0_item = destinations_type_0_item_data.to_dict()
                destinations.append(destinations_type_0_item)

        else:
            destinations = self.destinations

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "available": available,
                "destinations": destinations,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_destination_dto import DatasetExportDestinationDTO

        d = dict(src_dict)
        available = d.pop("available")

        def _parse_destinations(
            data: object,
        ) -> list[DatasetExportDestinationDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                destinations_type_0 = []
                _destinations_type_0 = data
                for destinations_type_0_item_data in _destinations_type_0:
                    destinations_type_0_item = DatasetExportDestinationDTO.from_dict(
                        destinations_type_0_item_data
                    )

                    destinations_type_0.append(destinations_type_0_item)

                return destinations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetExportDestinationDTO] | None, data)

        destinations = _parse_destinations(d.pop("destinations"))

        schema = d.pop("$schema", UNSET)

        destinations_output_body = cls(
            available=available,
            destinations=destinations,
            schema=schema,
        )

        return destinations_output_body
