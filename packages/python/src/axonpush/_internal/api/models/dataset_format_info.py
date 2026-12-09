from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetFormatInfo")


@_attrs_define
class DatasetFormatInfo:
    """
    Attributes:
        description (str):
        extension (str):
        id (str):
        label (str):
        schema (str):
    """

    description: str
    extension: str
    id: str
    label: str
    schema: str

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        extension = self.extension

        id = self.id

        label = self.label

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "extension": extension,
                "id": id,
                "label": label,
                "schema": schema,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        extension = d.pop("extension")

        id = d.pop("id")

        label = d.pop("label")

        schema = d.pop("schema")

        dataset_format_info = cls(
            description=description,
            extension=extension,
            id=id,
            label=label,
            schema=schema,
        )

        return dataset_format_info
