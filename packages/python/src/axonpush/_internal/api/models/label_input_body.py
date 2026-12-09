from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LabelInputBody")


@_attrs_define
class LabelInputBody:
    """
    Attributes:
        version (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    version: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        label_input_body = cls(
            version=version,
            schema=schema,
        )

        return label_input_body
