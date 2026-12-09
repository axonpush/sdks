from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateScoreInputBody")


@_attrs_define
class UpdateScoreInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        comment (str | Unset):
        value (Any | Unset): A new number, boolean or string of the same type
    """

    schema: str | Unset = UNSET
    comment: str | Unset = UNSET
    value: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        comment = self.comment

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if comment is not UNSET:
            field_dict["comment"] = comment
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        comment = d.pop("comment", UNSET)

        value = d.pop("value", UNSET)

        update_score_input_body = cls(
            schema=schema,
            comment=comment,
            value=value,
        )

        return update_score_input_body
