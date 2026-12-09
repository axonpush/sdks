from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QueryFunctionDTO")


@_attrs_define
class QueryFunctionDTO:
    """
    Attributes:
        aggregate (bool):
        description (str):
        name (str):
        signature (str):
    """

    aggregate: bool
    description: str
    name: str
    signature: str

    def to_dict(self) -> dict[str, Any]:
        aggregate = self.aggregate

        description = self.description

        name = self.name

        signature = self.signature

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "aggregate": aggregate,
                "description": description,
                "name": name,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aggregate = d.pop("aggregate")

        description = d.pop("description")

        name = d.pop("name")

        signature = d.pop("signature")

        query_function_dto = cls(
            aggregate=aggregate,
            description=description,
            name=name,
            signature=signature,
        )

        return query_function_dto
