from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.score_config_body_data_type import ScoreConfigBodyDataType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.score_category import ScoreCategory


T = TypeVar("T", bound="ScoreConfigBody")


@_attrs_define
class ScoreConfigBody:
    """
    Attributes:
        data_type (ScoreConfigBodyDataType):
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        categories (list[ScoreCategory] | None | Unset):
        description (str | Unset):
        max_value (float | Unset):
        min_value (float | Unset):
    """

    data_type: ScoreConfigBodyDataType
    name: str
    schema: str | Unset = UNSET
    categories: list[ScoreCategory] | None | Unset = UNSET
    description: str | Unset = UNSET
    max_value: float | Unset = UNSET
    min_value: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.score_category import ScoreCategory

        data_type = self.data_type.value

        name = self.name

        schema = self.schema

        categories: list[dict[str, Any]] | None | Unset
        if isinstance(self.categories, Unset):
            categories = UNSET
        elif isinstance(self.categories, list):
            categories = []
            for categories_type_0_item_data in self.categories:
                categories_type_0_item = categories_type_0_item_data.to_dict()
                categories.append(categories_type_0_item)

        else:
            categories = self.categories

        description = self.description

        max_value = self.max_value

        min_value = self.min_value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dataType": data_type,
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if categories is not UNSET:
            field_dict["categories"] = categories
        if description is not UNSET:
            field_dict["description"] = description
        if max_value is not UNSET:
            field_dict["maxValue"] = max_value
        if min_value is not UNSET:
            field_dict["minValue"] = min_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.score_category import ScoreCategory

        d = dict(src_dict)
        data_type = ScoreConfigBodyDataType(d.pop("dataType"))

        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        def _parse_categories(data: object) -> list[ScoreCategory] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                categories_type_0 = []
                _categories_type_0 = data
                for categories_type_0_item_data in _categories_type_0:
                    categories_type_0_item = ScoreCategory.from_dict(
                        categories_type_0_item_data
                    )

                    categories_type_0.append(categories_type_0_item)

                return categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScoreCategory] | None | Unset, data)

        categories = _parse_categories(d.pop("categories", UNSET))

        description = d.pop("description", UNSET)

        max_value = d.pop("maxValue", UNSET)

        min_value = d.pop("minValue", UNSET)

        score_config_body = cls(
            data_type=data_type,
            name=name,
            schema=schema,
            categories=categories,
            description=description,
            max_value=max_value,
            min_value=min_value,
        )

        return score_config_body
