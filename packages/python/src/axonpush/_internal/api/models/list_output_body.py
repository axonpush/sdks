from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.price import Price
    from ..models.registry_info import RegistryInfo


T = TypeVar("T", bound="ListOutputBody")


@_attrs_define
class ListOutputBody:
    """
    Attributes:
        prices (list[Price] | None):
        registry (RegistryInfo):
        total (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    prices: list[Price] | None
    registry: RegistryInfo
    total: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.price import Price
        from ..models.registry_info import RegistryInfo

        prices: list[dict[str, Any]] | None
        if isinstance(self.prices, list):
            prices = []
            for prices_type_0_item_data in self.prices:
                prices_type_0_item = prices_type_0_item_data.to_dict()
                prices.append(prices_type_0_item)

        else:
            prices = self.prices

        registry = self.registry.to_dict()

        total = self.total

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "prices": prices,
                "registry": registry,
                "total": total,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price import Price
        from ..models.registry_info import RegistryInfo

        d = dict(src_dict)

        def _parse_prices(data: object) -> list[Price] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prices_type_0 = []
                _prices_type_0 = data
                for prices_type_0_item_data in _prices_type_0:
                    prices_type_0_item = Price.from_dict(prices_type_0_item_data)

                    prices_type_0.append(prices_type_0_item)

                return prices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Price] | None, data)

        prices = _parse_prices(d.pop("prices"))

        registry = RegistryInfo.from_dict(d.pop("registry"))

        total = d.pop("total")

        schema = d.pop("$schema", UNSET)

        list_output_body = cls(
            prices=prices,
            registry=registry,
            total=total,
            schema=schema,
        )

        return list_output_body
