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


T = TypeVar("T", bound="CreateReplayInputBody")


@_attrs_define
class CreateReplayInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        credential_id (str | Unset): Defaults to the credential matching the step's provider, else the first configured
        messages (list[ReplayMessage] | None | Unset): Replaces the step's input messages
        model (str | Unset): Defaults to the step's model
        params (ReplayParams | Unset):
        system (str | Unset): Replaces the step's system instructions
        tools (list[ReplayTool] | Unset): Replaces the tools offered
    """

    schema: str | Unset = UNSET
    credential_id: str | Unset = UNSET
    messages: list[ReplayMessage] | None | Unset = UNSET
    model: str | Unset = UNSET
    params: ReplayParams | Unset = UNSET
    system: str | Unset = UNSET
    tools: list[ReplayTool] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.replay_message import ReplayMessage
        from ..models.replay_params import ReplayParams
        from ..models.replay_tool import ReplayTool

        schema = self.schema

        credential_id = self.credential_id

        messages: list[dict[str, Any]] | None | Unset
        if isinstance(self.messages, Unset):
            messages = UNSET
        elif isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)

        else:
            messages = self.messages

        model = self.model

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        system = self.system

        tools: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tools, Unset):
            tools = []
            for tools_item_data in self.tools:
                tools_item = tools_item_data.to_dict()
                tools.append(tools_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if credential_id is not UNSET:
            field_dict["credentialId"] = credential_id
        if messages is not UNSET:
            field_dict["messages"] = messages
        if model is not UNSET:
            field_dict["model"] = model
        if params is not UNSET:
            field_dict["params"] = params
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
        schema = d.pop("$schema", UNSET)

        credential_id = d.pop("credentialId", UNSET)

        def _parse_messages(data: object) -> list[ReplayMessage] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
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
            return cast(list[ReplayMessage] | None | Unset, data)

        messages = _parse_messages(d.pop("messages", UNSET))

        model = d.pop("model", UNSET)

        _params = d.pop("params", UNSET)
        params: ReplayParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ReplayParams.from_dict(_params)

        system = d.pop("system", UNSET)

        _tools = d.pop("tools", UNSET)
        tools: list[ReplayTool] | Unset = UNSET
        if _tools is not UNSET:
            tools = []
            for tools_item_data in _tools:
                tools_item = ReplayTool.from_dict(tools_item_data)

                tools.append(tools_item)

        create_replay_input_body = cls(
            schema=schema,
            credential_id=credential_id,
            messages=messages,
            model=model,
            params=params,
            system=system,
            tools=tools,
        )

        return create_replay_input_body
