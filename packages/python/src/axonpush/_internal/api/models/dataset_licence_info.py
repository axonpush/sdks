from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetLicenceInfo")


@_attrs_define
class DatasetLicenceInfo:
    """
    Attributes:
        hugging_face (str):
        id (str):
        name (str):
        text_required (bool):
        url (str | Unset):
    """

    hugging_face: str
    id: str
    name: str
    text_required: bool
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        hugging_face = self.hugging_face

        id = self.id

        name = self.name

        text_required = self.text_required

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "huggingFace": hugging_face,
                "id": id,
                "name": name,
                "textRequired": text_required,
            }
        )
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hugging_face = d.pop("huggingFace")

        id = d.pop("id")

        name = d.pop("name")

        text_required = d.pop("textRequired")

        url = d.pop("url", UNSET)

        dataset_licence_info = cls(
            hugging_face=hugging_face,
            id=id,
            name=name,
            text_required=text_required,
            url=url,
        )

        return dataset_licence_info
