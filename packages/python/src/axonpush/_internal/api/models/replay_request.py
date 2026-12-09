from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.replay_message import ReplayMessage
    from ..models.replay_params import ReplayParams
    from ..models.replay_tool import ReplayTool


T = TypeVar("T", bound="ReplayRequest")


@_attrs_define
class ReplayRequest:
    """
    Attributes:
        messages (list[ReplayMessage] | None):
        model (str):
        params (ReplayParams):
        system (str | Unset):
        tools (list[ReplayTool] | None | Unset):
    """

    messages: list[ReplayMessage] | None
    model: str
    params: ReplayParams
    system: str | Unset = UNSET
    tools: list[ReplayTool] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.replay_message import ReplayMessage
        from ..models.replay_params import ReplayParams
        from ..models.replay_tool import ReplayTool

        messages: list[dict[str, Any]] | None
        if isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)

        else:
            messages = self.messages

        model = self.model

        params = self.params.to_dict()

        system = self.system

        tools: list[dict[str, Any]] | None | Unset
        if isinstance(self.tools, Unset):
            tools = UNSET
        elif isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)

        else:
            tools = self.tools

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "messages": messages,
                "model": model,
                "params": params,
            }
        )
        if system is not UNSET:
            field_dict["system"] = system
        if tools is not UNSET:
            field_dict["tools"] = tools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.replay_message import ReplayMessage
        from ..models.replay_params import ReplayParams
        from ..models.replay_tool import ReplayTool

        d = dict(src_dict)

        def _parse_messages(data: object) -> list[ReplayMessage] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                messages_type_0 = []
                _messages_type_0 = data
                for messages_type_0_item_data in _messages_type_0:
                    messages_type_0_item = ReplayMessage.from_dict(
                        messages_type_0_item_data
                    )

                    messages_type_0.append(messages_type_0_item)

                return messages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReplayMessage] | None, data)

        messages = _parse_messages(d.pop("messages"))

        model = d.pop("model")

        params = ReplayParams.from_dict(d.pop("params"))

        system = d.pop("system", UNSET)

        def _parse_tools(data: object) -> list[ReplayTool] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in _tools_type_0:
                    tools_type_0_item = ReplayTool.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReplayTool] | None | Unset, data)

        tools = _parse_tools(d.pop("tools", UNSET))

        replay_request = cls(
            messages=messages,
            model=model,
            params=params,
            system=system,
            tools=tools,
        )

        return replay_request
