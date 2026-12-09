from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChangeOutputBody")


@_attrs_define
class ChangeOutputBody:
    """
    Attributes:
        added (int):
        version (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
        skipped (int | Unset):
    """

    added: int
    version: int
    schema: str | Unset = UNSET
    skipped: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        added = self.added

        version = self.version

        schema = self.schema

        skipped = self.skipped

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "added": added,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if skipped is not UNSET:
            field_dict["skipped"] = skipped

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        added = d.pop("added")

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        skipped = d.pop("skipped", UNSET)

        change_output_body = cls(
            added=added,
            version=version,
            schema=schema,
            skipped=skipped,
        )

        return change_output_body
