from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prompt_dto_labels import PromptDTOLabels


T = TypeVar("T", bound="PromptDTO")


@_attrs_define
class PromptDTO:
    """
    Attributes:
        created_at (str):
        description (str):
        id (str):
        labels (PromptDTOLabels):
        latest_version (int):
        name (str):
        tags (list[str] | None):
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    created_at: str
    description: str
    id: str
    labels: PromptDTOLabels
    latest_version: int
    name: str
    tags: list[str] | None
    updated_at: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.prompt_dto_labels import PromptDTOLabels

        created_at = self.created_at

        description = self.description

        id = self.id

        labels = self.labels.to_dict()

        latest_version = self.latest_version

        name = self.name

        tags: list[str] | None
        if isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        updated_at = self.updated_at

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "description": description,
                "id": id,
                "labels": labels,
                "latestVersion": latest_version,
                "name": name,
                "tags": tags,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prompt_dto_labels import PromptDTOLabels

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        description = d.pop("description")

        id = d.pop("id")

        labels = PromptDTOLabels.from_dict(d.pop("labels"))

        latest_version = d.pop("latestVersion")

        name = d.pop("name")

        def _parse_tags(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        tags = _parse_tags(d.pop("tags"))

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        prompt_dto = cls(
            created_at=created_at,
            description=description,
            id=id,
            labels=labels,
            latest_version=latest_version,
            name=name,
            tags=tags,
            updated_at=updated_at,
            schema=schema,
        )

        return prompt_dto
