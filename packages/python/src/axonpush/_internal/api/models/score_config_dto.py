from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.score_config_dto_data_type import ScoreConfigDTODataType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.score_category import ScoreCategory


T = TypeVar("T", bound="ScoreConfigDTO")


@_attrs_define
class ScoreConfigDTO:
    """
    Attributes:
        archived (bool):
        categories (list[ScoreCategory] | None):
        created_at (str):
        data_type (ScoreConfigDTODataType):
        description (str):
        id (str):
        name (str):
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        max_value (float | Unset):
        min_value (float | Unset):
    """

    archived: bool
    categories: list[ScoreCategory] | None
    created_at: str
    data_type: ScoreConfigDTODataType
    description: str
    id: str
    name: str
    updated_at: str
    schema: str | Unset = UNSET
    max_value: float | Unset = UNSET
    min_value: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.score_category import ScoreCategory

        archived = self.archived

        categories: list[dict[str, Any]] | None
        if isinstance(self.categories, list):
            categories = []
            for categories_type_0_item_data in self.categories:
                categories_type_0_item = categories_type_0_item_data.to_dict()
                categories.append(categories_type_0_item)

        else:
            categories = self.categories

        created_at = self.created_at

        data_type = self.data_type.value

        description = self.description

        id = self.id

        name = self.name

        updated_at = self.updated_at

        schema = self.schema

        max_value = self.max_value

        min_value = self.min_value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "archived": archived,
                "categories": categories,
                "createdAt": created_at,
                "dataType": data_type,
                "description": description,
                "id": id,
                "name": name,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if max_value is not UNSET:
            field_dict["maxValue"] = max_value
        if min_value is not UNSET:
            field_dict["minValue"] = min_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.score_category import ScoreCategory

        d = dict(src_dict)
        archived = d.pop("archived")

        def _parse_categories(data: object) -> list[ScoreCategory] | None:
            if data is None:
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
            return cast(list[ScoreCategory] | None, data)

        categories = _parse_categories(d.pop("categories"))

        created_at = d.pop("createdAt")

        data_type = ScoreConfigDTODataType(d.pop("dataType"))

        description = d.pop("description")

        id = d.pop("id")

        name = d.pop("name")

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        max_value = d.pop("maxValue", UNSET)

        min_value = d.pop("minValue", UNSET)

        score_config_dto = cls(
            archived=archived,
            categories=categories,
            created_at=created_at,
            data_type=data_type,
            description=description,
            id=id,
            name=name,
            updated_at=updated_at,
            schema=schema,
            max_value=max_value,
            min_value=min_value,
        )

        return score_config_dto
