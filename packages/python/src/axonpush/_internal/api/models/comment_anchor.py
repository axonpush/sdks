from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommentAnchor")


@_attrs_define
class CommentAnchor:
    """
    Attributes:
        end (int):
        field (str): Which text: input, output or an attribute key
        quote (str): The selected text, so the anchor can be found again or marked detached
        start (int):
    """

    end: int
    field: str
    quote: str
    start: int

    def to_dict(self) -> dict[str, Any]:
        end = self.end

        field = self.field

        quote = self.quote

        start = self.start

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "end": end,
                "field": field,
                "quote": quote,
                "start": start,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end = d.pop("end")

        field = d.pop("field")

        quote = d.pop("quote")

        start = d.pop("start")

        comment_anchor = cls(
            end=end,
            field=field,
            quote=quote,
            start=start,
        )

        return comment_anchor
