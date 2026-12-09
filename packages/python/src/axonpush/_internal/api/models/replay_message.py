from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.replay_message_role import ReplayMessageRole
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.replay_tool_call import ReplayToolCall


T = TypeVar("T", bound="ReplayMessage")


@_attrs_define
class ReplayMessage:
    """
    Attributes:
        content (str):
        role (ReplayMessageRole):
        tool_call_id (str | Unset):
        tool_calls (list[ReplayToolCall] | None | Unset):
    """

    content: str
    role: ReplayMessageRole
    tool_call_id: str | Unset = UNSET
    tool_calls: list[ReplayToolCall] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.replay_tool_call import ReplayToolCall

        content = self.content

        role = self.role.value

        tool_call_id = self.tool_call_id

        tool_calls: list[dict[str, Any]] | None | Unset
        if isinstance(self.tool_calls, Unset):
            tool_calls = UNSET
        elif isinstance(self.tool_calls, list):
            tool_calls = []
            for tool_calls_type_0_item_data in self.tool_calls:
                tool_calls_type_0_item = tool_calls_type_0_item_data.to_dict()
                tool_calls.append(tool_calls_type_0_item)

        else:
            tool_calls = self.tool_calls

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
                "role": role,
            }
        )
        if tool_call_id is not UNSET:
            field_dict["toolCallId"] = tool_call_id
        if tool_calls is not UNSET:
            field_dict["toolCalls"] = tool_calls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.replay_tool_call import ReplayToolCall

        d = dict(src_dict)
        content = d.pop("content")

        role = ReplayMessageRole(d.pop("role"))

        tool_call_id = d.pop("toolCallId", UNSET)

        def _parse_tool_calls(data: object) -> list[ReplayToolCall] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tool_calls_type_0 = []
                _tool_calls_type_0 = data
                for tool_calls_type_0_item_data in _tool_calls_type_0:
                    tool_calls_type_0_item = ReplayToolCall.from_dict(
                        tool_calls_type_0_item_data
                    )

                    tool_calls_type_0.append(tool_calls_type_0_item)

                return tool_calls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReplayToolCall] | None | Unset, data)

        tool_calls = _parse_tool_calls(d.pop("toolCalls", UNSET))

        replay_message = cls(
            content=content,
            role=role,
            tool_call_id=tool_call_id,
            tool_calls=tool_calls,
        )

        return replay_message
