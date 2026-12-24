from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.open_arguments import OpenArguments


T = TypeVar("T", bound="Open")


@_attrs_define
class Open:
    """
    Attributes:
        arguments (OpenArguments):
        operation (str):
    """

    arguments: OpenArguments
    operation: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.open_arguments import OpenArguments

        arguments = self.arguments.to_dict()

        operation = self.operation

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "arguments": arguments,
                "operation": operation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_arguments import OpenArguments

        d = dict(src_dict)
        arguments = OpenArguments.from_dict(d.pop("arguments"))

        operation = d.pop("operation")

        open_ = cls(
            arguments=arguments,
            operation=operation,
        )

        return open_
