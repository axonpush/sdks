from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage
    from ..models.chat_tool import ChatTool
    from ..models.model_params import ModelParams
    from ..models.playground_request_variables import PlaygroundRequestVariables


T = TypeVar("T", bound="PlaygroundRequest")


@_attrs_define
class PlaygroundRequest:
    """
    Attributes:
        credential_id (str):
        messages (list[ChatMessage] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        json_mode (bool | Unset): Ask for a JSON object where the provider supports it
        model (str | Unset): Defaults to the credential's model
        params (ModelParams | Unset):
        tools (list[ChatTool] | None | Unset):
        variables (PlaygroundRequestVariables | Unset): Values for {{variables}} in the messages
    """

    credential_id: str
    messages: list[ChatMessage] | None
    schema: str | Unset = UNSET
    json_mode: bool | Unset = UNSET
    model: str | Unset = UNSET
    params: ModelParams | Unset = UNSET
    tools: list[ChatTool] | None | Unset = UNSET
    variables: PlaygroundRequestVariables | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage
        from ..models.chat_tool import ChatTool
        from ..models.model_params import ModelParams
        from ..models.playground_request_variables import PlaygroundRequestVariables

        credential_id = self.credential_id

        messages: list[dict[str, Any]] | None
        if isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)

        else:
            messages = self.messages

        schema = self.schema

        json_mode = self.json_mode

        model = self.model

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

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

        variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "credentialId": credential_id,
                "messages": messages,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if json_mode is not UNSET:
            field_dict["jsonMode"] = json_mode
        if model is not UNSET:
            field_dict["model"] = model
        if params is not UNSET:
            field_dict["params"] = params
        if tools is not UNSET:
            field_dict["tools"] = tools
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_message import ChatMessage
        from ..models.chat_tool import ChatTool
        from ..models.model_params import ModelParams
        from ..models.playground_request_variables import PlaygroundRequestVariables

        d = dict(src_dict)
        credential_id = d.pop("credentialId")

        def _parse_messages(data: object) -> list[ChatMessage] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                messages_type_0 = []
                _messages_type_0 = data
                for messages_type_0_item_data in _messages_type_0:
                    messages_type_0_item = ChatMessage.from_dict(
                        messages_type_0_item_data
                    )

                    messages_type_0.append(messages_type_0_item)

                return messages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChatMessage] | None, data)

        messages = _parse_messages(d.pop("messages"))

        schema = d.pop("$schema", UNSET)

        json_mode = d.pop("jsonMode", UNSET)

        model = d.pop("model", UNSET)

        _params = d.pop("params", UNSET)
        params: ModelParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ModelParams.from_dict(_params)

        def _parse_tools(data: object) -> list[ChatTool] | None | Unset:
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
                    tools_type_0_item = ChatTool.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChatTool] | None | Unset, data)

        tools = _parse_tools(d.pop("tools", UNSET))

        _variables = d.pop("variables", UNSET)
        variables: PlaygroundRequestVariables | Unset
        if isinstance(_variables, Unset):
            variables = UNSET
        else:
            variables = PlaygroundRequestVariables.from_dict(_variables)

        playground_request = cls(
            credential_id=credential_id,
            messages=messages,
            schema=schema,
            json_mode=json_mode,
            model=model,
            params=params,
            tools=tools,
            variables=variables,
        )

        return playground_request
