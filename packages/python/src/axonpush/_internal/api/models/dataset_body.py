from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_body_metadata import DatasetBodyMetadata


T = TypeVar("T", bound="DatasetBody")


@_attrs_define
class DatasetBody:
    """
    Attributes:
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        metadata (DatasetBodyMetadata | Unset):
    """

    name: str
    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    metadata: DatasetBodyMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_body_metadata import DatasetBodyMetadata

        name = self.name

        schema = self.schema

        description = self.description

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_body_metadata import DatasetBodyMetadata

        d = dict(src_dict)
        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: DatasetBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = DatasetBodyMetadata.from_dict(_metadata)

        dataset_body = cls(
            name=name,
            schema=schema,
            description=description,
            metadata=metadata,
        )

        return dataset_body
