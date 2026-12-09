from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SpanFieldChange")


@_attrs_define
class SpanFieldChange:
    """
    Attributes:
        field (str): A column such as status, or attributes.<key>
        after (str | Unset):
        before (str | Unset):
    """

    field: str
    after: str | Unset = UNSET
    before: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        after = self.after

        before = self.before

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "field": field,
            }
        )
        if after is not UNSET:
            field_dict["after"] = after
        if before is not UNSET:
            field_dict["before"] = before

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field")

        after = d.pop("after", UNSET)

        before = d.pop("before", UNSET)

        span_field_change = cls(
            field=field,
            after=after,
            before=before,
        )

        return span_field_change
