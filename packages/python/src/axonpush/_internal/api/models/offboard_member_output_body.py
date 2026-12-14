from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OffboardMemberOutputBody")


@_attrs_define
class OffboardMemberOutputBody:
    """
    Attributes:
        revoked (int):
        transferred (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    revoked: int
    transferred: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        revoked = self.revoked

        transferred = self.transferred

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revoked": revoked,
                "transferred": transferred,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        revoked = d.pop("revoked")

        transferred = d.pop("transferred")

        schema = d.pop("$schema", UNSET)

        offboard_member_output_body = cls(
            revoked=revoked,
            transferred=transferred,
            schema=schema,
        )

        return offboard_member_output_body
