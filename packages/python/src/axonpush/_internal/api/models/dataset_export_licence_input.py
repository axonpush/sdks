from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_licence_input_id import DatasetExportLicenceInputId
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportLicenceInput")


@_attrs_define
class DatasetExportLicenceInput:
    """
    Attributes:
        id (DatasetExportLicenceInputId):
        name (str | Unset): Required for custom
        text (str | Unset): Licence terms; required for proprietary and custom
    """

    id: DatasetExportLicenceInputId
    name: str | Unset = UNSET
    text: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id.value

        name = self.name

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if text is not UNSET:
            field_dict["text"] = text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = DatasetExportLicenceInputId(d.pop("id"))

        name = d.pop("name", UNSET)

        text = d.pop("text", UNSET)

        dataset_export_licence_input = cls(
            id=id,
            name=name,
            text=text,
        )

        return dataset_export_licence_input
