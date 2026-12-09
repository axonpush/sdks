from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddItemsOutputBody")


@_attrs_define
class AddItemsOutputBody:
    """
    Attributes:
        added (int):
        skipped (int): Items already in the queue
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    added: int
    skipped: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        added = self.added

        skipped = self.skipped

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "added": added,
                "skipped": skipped,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        added = d.pop("added")

        skipped = d.pop("skipped")

        schema = d.pop("$schema", UNSET)

        add_items_output_body = cls(
            added=added,
            skipped=skipped,
            schema=schema,
        )

        return add_items_output_body
