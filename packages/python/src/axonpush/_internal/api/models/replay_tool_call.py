from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReplayToolCall")


@_attrs_define
class ReplayToolCall:
    """
    Attributes:
        name (str):
        arguments (Any | Unset):
        id (str | Unset):
    """

    name: str
    arguments: Any | Unset = UNSET
    id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        arguments = self.arguments

        id = self.id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if arguments is not UNSET:
            field_dict["arguments"] = arguments
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        arguments = d.pop("arguments", UNSET)

        id = d.pop("id", UNSET)

        replay_tool_call = cls(
            name=name,
            arguments=arguments,
            id=id,
        )

        return replay_tool_call
