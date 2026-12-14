from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GenerateInputBody")


@_attrs_define
class GenerateInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        period (str | Unset): Month, YYYY-MM; defaults to the previous month in the studio timezone
    """

    schema: str | Unset = UNSET
    period: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        period = self.period

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if period is not UNSET:
            field_dict["period"] = period

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        period = d.pop("period", UNSET)

        generate_input_body = cls(
            schema=schema,
            period=period,
        )

        return generate_input_body
