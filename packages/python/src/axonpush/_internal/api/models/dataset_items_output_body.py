from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_item_dto import DatasetItemDTO


T = TypeVar("T", bound="DatasetItemsOutputBody")


@_attrs_define
class DatasetItemsOutputBody:
    """
    Attributes:
        items (list[DatasetItemDTO] | None):
        total (int):
        version (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    items: list[DatasetItemDTO] | None
    total: int
    version: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_item_dto import DatasetItemDTO

        items: list[dict[str, Any]] | None
        if isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        total = self.total

        version = self.version

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
                "total": total,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_item_dto import DatasetItemDTO

        d = dict(src_dict)

        def _parse_items(data: object) -> list[DatasetItemDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = DatasetItemDTO.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetItemDTO] | None, data)

        items = _parse_items(d.pop("items"))

        total = d.pop("total")

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        dataset_items_output_body = cls(
            items=items,
            total=total,
            version=version,
            schema=schema,
        )

        return dataset_items_output_body
