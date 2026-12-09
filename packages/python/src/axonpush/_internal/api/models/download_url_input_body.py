from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DownloadURLInputBody")


@_attrs_define
class DownloadURLInputBody:
    """
    Attributes:
        file (str): A file name from the run, e.g. manifest.json
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    file: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        file = self.file

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "file": file,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = d.pop("file")

        schema = d.pop("$schema", UNSET)

        download_url_input_body = cls(
            file=file,
            schema=schema,
        )

        return download_url_input_body
