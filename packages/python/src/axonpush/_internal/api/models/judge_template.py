from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage
    from ..models.judge_output import JudgeOutput


T = TypeVar("T", bound="JudgeTemplate")


@_attrs_define
class JudgeTemplate:
    """
    Attributes:
        description (str):
        id (str):
        level (str):
        messages (list[ChatMessage] | None):
        name (str):
        output (JudgeOutput):
        score_name (str):
    """

    description: str
    id: str
    level: str
    messages: list[ChatMessage] | None
    name: str
    output: JudgeOutput
    score_name: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage
        from ..models.judge_output import JudgeOutput

        description = self.description

        id = self.id

        level = self.level

        messages: list[dict[str, Any]] | None
        if isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)

        else:
            messages = self.messages

        name = self.name

        output = self.output.to_dict()

        score_name = self.score_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "id": id,
                "level": level,
                "messages": messages,
                "name": name,
                "output": output,
                "scoreName": score_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_message import ChatMessage
        from ..models.judge_output import JudgeOutput

        d = dict(src_dict)
        description = d.pop("description")

        id = d.pop("id")

        level = d.pop("level")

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

        name = d.pop("name")

        output = JudgeOutput.from_dict(d.pop("output"))

        score_name = d.pop("scoreName")

        judge_template = cls(
            description=description,
            id=id,
            level=level,
            messages=messages,
            name=name,
            output=output,
            score_name=score_name,
        )

        return judge_template
