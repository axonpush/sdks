from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportDownloadURL")


@_attrs_define
class DatasetExportDownloadURL:
    """
    Attributes:
        expires_at (str):
        file (str):
        url (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    expires_at: str
    file: str
    url: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at

        file = self.file

        url = self.url

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expiresAt": expires_at,
                "file": file,
                "url": url,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expires_at = d.pop("expiresAt")

        file = d.pop("file")

        url = d.pop("url")

        schema = d.pop("$schema", UNSET)

        dataset_export_download_url = cls(
            expires_at=expires_at,
            file=file,
            url=url,
            schema=schema,
        )

        return dataset_export_download_url
