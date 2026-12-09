from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChatToolCall")


@_attrs_define
class ChatToolCall:
    """
    Attributes:
        arguments (str):
        name (str):
        id (str | Unset):
    """

    arguments: str
    name: str
    id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        arguments = self.arguments

        name = self.name

        id = self.id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "arguments": arguments,
                "name": name,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        arguments = d.pop("arguments")

        name = d.pop("name")

        id = d.pop("id", UNSET)

        chat_tool_call = cls(
            arguments=arguments,
            name=name,
            id=id,
        )

        return chat_tool_call
