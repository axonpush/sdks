from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportFileDTO")


@_attrs_define
class DatasetExportFileDTO:
    """
    Attributes:
        bytes_ (int):
        content_type (str):
        name (str):
        records (int):
        sha256 (str):
    """

    bytes_: int
    content_type: str
    name: str
    records: int
    sha256: str

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        content_type = self.content_type

        name = self.name

        records = self.records

        sha256 = self.sha256

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "contentType": content_type,
                "name": name,
                "records": records,
                "sha256": sha256,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        content_type = d.pop("contentType")

        name = d.pop("name")

        records = d.pop("records")

        sha256 = d.pop("sha256")

        dataset_export_file_dto = cls(
            bytes_=bytes_,
            content_type=content_type,
            name=name,
            records=records,
            sha256=sha256,
        )

        return dataset_export_file_dto
