from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_dto_metadata import DatasetDTOMetadata


T = TypeVar("T", bound="DatasetDTO")


@_attrs_define
class DatasetDTO:
    """
    Attributes:
        created_at (str):
        description (str):
        id (str):
        item_count (int):
        metadata (DatasetDTOMetadata):
        name (str):
        updated_at (str):
        version (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    created_at: str
    description: str
    id: str
    item_count: int
    metadata: DatasetDTOMetadata
    name: str
    updated_at: str
    version: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_dto_metadata import DatasetDTOMetadata

        created_at = self.created_at

        description = self.description

        id = self.id

        item_count = self.item_count

        metadata = self.metadata.to_dict()

        name = self.name

        updated_at = self.updated_at

        version = self.version

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "description": description,
                "id": id,
                "itemCount": item_count,
                "metadata": metadata,
                "name": name,
                "updatedAt": updated_at,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_dto_metadata import DatasetDTOMetadata

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        description = d.pop("description")

        id = d.pop("id")

        item_count = d.pop("itemCount")

        metadata = DatasetDTOMetadata.from_dict(d.pop("metadata"))

        name = d.pop("name")

        updated_at = d.pop("updatedAt")

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        dataset_dto = cls(
            created_at=created_at,
            description=description,
            id=id,
            item_count=item_count,
            metadata=metadata,
            name=name,
            updated_at=updated_at,
            version=version,
            schema=schema,
        )

        return dataset_dto
