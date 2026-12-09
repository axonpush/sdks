from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.prompt_version_body_type import PromptVersionBodyType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage
    from ..models.model_params import ModelParams
    from ..models.prompt_version_body_config import PromptVersionBodyConfig


T = TypeVar("T", bound="PromptVersionBody")


@_attrs_define
class PromptVersionBody:
    """
    Attributes:
        type_ (PromptVersionBodyType): chat is a list of messages; text is a single template
        commit_message (str | Unset):
        config (PromptVersionBodyConfig | Unset): Anything else the application reads, e.g. tools or a response format
        credential_id (str | Unset): The model credential the playground and experiments use
        messages (list[ChatMessage] | None | Unset):
        model (str | Unset):
        params (ModelParams | Unset):
        text (str | Unset):
    """

    type_: PromptVersionBodyType
    commit_message: str | Unset = UNSET
    config: PromptVersionBodyConfig | Unset = UNSET
    credential_id: str | Unset = UNSET
    messages: list[ChatMessage] | None | Unset = UNSET
    model: str | Unset = UNSET
    params: ModelParams | Unset = UNSET
    text: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage
        from ..models.model_params import ModelParams
        from ..models.prompt_version_body_config import PromptVersionBodyConfig

        type_ = self.type_.value

        commit_message = self.commit_message

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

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

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if commit_message is not UNSET:
            field_dict["commitMessage"] = commit_message
        if config is not UNSET:
            field_dict["config"] = config
        if credential_id is not UNSET:
            field_dict["credentialId"] = credential_id
        if messages is not UNSET:
            field_dict["messages"] = messages
        if model is not UNSET:
            field_dict["model"] = model
        if params is not UNSET:
            field_dict["params"] = params
        if text is not UNSET:
            field_dict["text"] = text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_message import ChatMessage
        from ..models.model_params import ModelParams
        from ..models.prompt_version_body_config import PromptVersionBodyConfig

        d = dict(src_dict)
        type_ = PromptVersionBodyType(d.pop("type"))

        commit_message = d.pop("commitMessage", UNSET)

        _config = d.pop("config", UNSET)
        config: PromptVersionBodyConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = PromptVersionBodyConfig.from_dict(_config)

        credential_id = d.pop("credentialId", UNSET)

        def _parse_messages(data: object) -> list[ChatMessage] | None | Unset:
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
                    messages_type_0_item = ChatMessage.from_dict(
                        messages_type_0_item_data
                    )

                    messages_type_0.append(messages_type_0_item)

                return messages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChatMessage] | None | Unset, data)

        messages = _parse_messages(d.pop("messages", UNSET))

        model = d.pop("model", UNSET)

        _params = d.pop("params", UNSET)
        params: ModelParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ModelParams.from_dict(_params)

        text = d.pop("text", UNSET)

        prompt_version_body = cls(
            type_=type_,
            commit_message=commit_message,
            config=config,
            credential_id=credential_id,
            messages=messages,
            model=model,
            params=params,
            text=text,
        )

        return prompt_version_body
