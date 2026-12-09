from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlainTerm")


@_attrs_define
class PlainTerm:
    """
    Attributes:
        filter_ (str):
        phrase (str):
    """

    filter_: str
    phrase: str

    def to_dict(self) -> dict[str, Any]:
        filter_ = self.filter_

        phrase = self.phrase

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "filter": filter_,
                "phrase": phrase,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        filter_ = d.pop("filter")

        phrase = d.pop("phrase")

        plain_term = cls(
            filter_=filter_,
            phrase=phrase,
        )

        return plain_term
