from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.conversation_dto import ConversationDTO


T = TypeVar("T", bound="ListConversationsOutputBody")


@_attrs_define
class ListConversationsOutputBody:
    """
    Attributes:
        conversations (list[ConversationDTO] | None):
        total_conversations (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    conversations: list[ConversationDTO] | None
    total_conversations: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.conversation_dto import ConversationDTO

        conversations: list[dict[str, Any]] | None
        if isinstance(self.conversations, list):
            conversations = []
            for conversations_type_0_item_data in self.conversations:
                conversations_type_0_item = conversations_type_0_item_data.to_dict()
                conversations.append(conversations_type_0_item)

        else:
            conversations = self.conversations

        total_conversations = self.total_conversations

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "conversations": conversations,
                "totalConversations": total_conversations,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conversation_dto import ConversationDTO

        d = dict(src_dict)

        def _parse_conversations(data: object) -> list[ConversationDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                conversations_type_0 = []
                _conversations_type_0 = data
                for conversations_type_0_item_data in _conversations_type_0:
                    conversations_type_0_item = ConversationDTO.from_dict(
                        conversations_type_0_item_data
                    )

                    conversations_type_0.append(conversations_type_0_item)

                return conversations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConversationDTO] | None, data)

        conversations = _parse_conversations(d.pop("conversations"))

        total_conversations = d.pop("totalConversations")

        schema = d.pop("$schema", UNSET)

        list_conversations_output_body = cls(
            conversations=conversations,
            total_conversations=total_conversations,
            schema=schema,
        )

        return list_conversations_output_body
