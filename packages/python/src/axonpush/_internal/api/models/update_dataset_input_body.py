from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_dataset_input_body_metadata import (
        UpdateDatasetInputBodyMetadata,
    )


T = TypeVar("T", bound="UpdateDatasetInputBody")


@_attrs_define
class UpdateDatasetInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        metadata (UpdateDatasetInputBodyMetadata | Unset):
        name (str | Unset):
    """

    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    metadata: UpdateDatasetInputBodyMetadata | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_dataset_input_body_metadata import (
            UpdateDatasetInputBodyMetadata,
        )

        schema = self.schema

        description = self.description

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_dataset_input_body_metadata import (
            UpdateDatasetInputBodyMetadata,
        )

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: UpdateDatasetInputBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UpdateDatasetInputBodyMetadata.from_dict(_metadata)

        name = d.pop("name", UNSET)

        update_dataset_input_body = cls(
            schema=schema,
            description=description,
            metadata=metadata,
            name=name,
        )

        return update_dataset_input_body
