from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelWork")


@_attrs_define
class ModelWork:
    """
    Attributes:
        calls (int):
        unpriced_calls (int): Calls missing from the cost because their model has no known price
    """

    calls: int
    unpriced_calls: int

    def to_dict(self) -> dict[str, Any]:
        calls = self.calls

        unpriced_calls = self.unpriced_calls

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calls": calls,
                "unpricedCalls": unpriced_calls,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        calls = d.pop("calls")

        unpriced_calls = d.pop("unpricedCalls")

        model_work = cls(
            calls=calls,
            unpriced_calls=unpriced_calls,
        )

        return model_work
