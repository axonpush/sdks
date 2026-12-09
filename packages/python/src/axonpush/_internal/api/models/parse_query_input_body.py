from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ParseQueryInputBody")


@_attrs_define
class ParseQueryInputBody:
    """
    Attributes:
        text (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    text: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "text": text,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        text = d.pop("text")

        schema = d.pop("$schema", UNSET)

        parse_query_input_body = cls(
            text=text,
            schema=schema,
        )

        return parse_query_input_body
