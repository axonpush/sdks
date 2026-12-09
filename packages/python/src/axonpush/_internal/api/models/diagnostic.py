from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Diagnostic")


@_attrs_define
class Diagnostic:
    """
    Attributes:
        end (int):
        message (str):
        start (int):
    """

    end: int
    message: str
    start: int

    def to_dict(self) -> dict[str, Any]:
        end = self.end

        message = self.message

        start = self.start

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "end": end,
                "message": message,
                "start": start,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end = d.pop("end")

        message = d.pop("message")

        start = d.pop("start")

        diagnostic = cls(
            end=end,
            message=message,
            start=start,
        )

        return diagnostic
