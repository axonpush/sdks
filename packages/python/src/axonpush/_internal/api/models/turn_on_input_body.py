from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TurnOnInputBody")


@_attrs_define
class TurnOnInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        destination (str | Unset): Email address; defaults to the organisation owner
    """

    schema: str | Unset = UNSET
    destination: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        destination = self.destination

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if destination is not UNSET:
            field_dict["destination"] = destination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        destination = d.pop("destination", UNSET)

        turn_on_input_body = cls(
            schema=schema,
            destination=destination,
        )

        return turn_on_input_body
