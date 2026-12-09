from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateCommentInputBody")


@_attrs_define
class UpdateCommentInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        body (str | Unset):
        resolved (bool | Unset):
    """

    schema: str | Unset = UNSET
    body: str | Unset = UNSET
    resolved: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        body = self.body

        resolved = self.resolved

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if body is not UNSET:
            field_dict["body"] = body
        if resolved is not UNSET:
            field_dict["resolved"] = resolved

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        body = d.pop("body", UNSET)

        resolved = d.pop("resolved", UNSET)

        update_comment_input_body = cls(
            schema=schema,
            body=body,
            resolved=resolved,
        )

        return update_comment_input_body
