from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_dto import ServiceDTO


T = TypeVar("T", bound="ListServicesOutputBody")


@_attrs_define
class ListServicesOutputBody:
    """
    Attributes:
        services (list[ServiceDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    services: list[ServiceDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.service_dto import ServiceDTO

        services: list[dict[str, Any]] | None
        if isinstance(self.services, list):
            services = []
            for services_type_0_item_data in self.services:
                services_type_0_item = services_type_0_item_data.to_dict()
                services.append(services_type_0_item)

        else:
            services = self.services

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "services": services,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_dto import ServiceDTO

        d = dict(src_dict)

        def _parse_services(data: object) -> list[ServiceDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                services_type_0 = []
                _services_type_0 = data
                for services_type_0_item_data in _services_type_0:
                    services_type_0_item = ServiceDTO.from_dict(
                        services_type_0_item_data
                    )

                    services_type_0.append(services_type_0_item)

                return services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ServiceDTO] | None, data)

        services = _parse_services(d.pop("services"))

        schema = d.pop("$schema", UNSET)

        list_services_output_body = cls(
            services=services,
            schema=schema,
        )

        return list_services_output_body
