from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage
    from ..models.model_response import ModelResponse


T = TypeVar("T", bound="PlaygroundRunOutputBody")


@_attrs_define
class PlaygroundRunOutputBody:
    """
    Attributes:
        messages (list[ChatMessage] | None): The messages sent, with variables filled
        response (ModelResponse):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    messages: list[ChatMessage] | None
    response: ModelResponse
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage
        from ..models.model_response import ModelResponse

        messages: list[dict[str, Any]] | None
        if isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)

        else:
            messages = self.messages

        response = self.response.to_dict()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "messages": messages,
                "response": response,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_message import ChatMessage
        from ..models.model_response import ModelResponse

        d = dict(src_dict)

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

        response = ModelResponse.from_dict(d.pop("response"))

        schema = d.pop("$schema", UNSET)

        playground_run_output_body = cls(
            messages=messages,
            response=response,
            schema=schema,
        )

        return playground_run_output_body
