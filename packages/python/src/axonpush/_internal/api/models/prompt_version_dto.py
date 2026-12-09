from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.prompt_version_dto_type import PromptVersionDTOType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage
    from ..models.model_params import ModelParams
    from ..models.prompt_version_dto_config import PromptVersionDTOConfig


T = TypeVar("T", bound="PromptVersionDTO")


@_attrs_define
class PromptVersionDTO:
    """
    Attributes:
        created_at (str):
        labels (list[str] | None):
        name (str):
        prompt_id (str):
        type_ (PromptVersionDTOType): chat is a list of messages; text is a single template
        variables (list[str] | None):
        version (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
        commit_message (str | Unset):
        config (PromptVersionDTOConfig | Unset): Anything else the application reads, e.g. tools or a response format
        created_by (str | Unset):
        credential_id (str | Unset): The model credential the playground and experiments use
        messages (list[ChatMessage] | None | Unset):
        model (str | Unset):
        params (ModelParams | Unset):
        text (str | Unset):
    """

    created_at: str
    labels: list[str] | None
    name: str
    prompt_id: str
    type_: PromptVersionDTOType
    variables: list[str] | None
    version: int
    schema: str | Unset = UNSET
    commit_message: str | Unset = UNSET
    config: PromptVersionDTOConfig | Unset = UNSET
    created_by: str | Unset = UNSET
    credential_id: str | Unset = UNSET
    messages: list[ChatMessage] | None | Unset = UNSET
    model: str | Unset = UNSET
    params: ModelParams | Unset = UNSET
    text: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage
        from ..models.model_params import ModelParams
        from ..models.prompt_version_dto_config import PromptVersionDTOConfig

        created_at = self.created_at

        labels: list[str] | None
        if isinstance(self.labels, list):
            labels = self.labels

        else:
            labels = self.labels

        name = self.name

        prompt_id = self.prompt_id

        type_ = self.type_.value

        variables: list[str] | None
        if isinstance(self.variables, list):
            variables = self.variables

        else:
            variables = self.variables

        version = self.version

        schema = self.schema

        commit_message = self.commit_message

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        created_by = self.created_by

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
                "createdAt": created_at,
                "labels": labels,
                "name": name,
                "promptId": prompt_id,
                "type": type_,
                "variables": variables,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if commit_message is not UNSET:
            field_dict["commitMessage"] = commit_message
        if config is not UNSET:
            field_dict["config"] = config
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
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
        from ..models.prompt_version_dto_config import PromptVersionDTOConfig

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        def _parse_labels(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                labels_type_0 = cast(list[str], data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        labels = _parse_labels(d.pop("labels"))

        name = d.pop("name")

        prompt_id = d.pop("promptId")

        type_ = PromptVersionDTOType(d.pop("type"))

        def _parse_variables(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                variables_type_0 = cast(list[str], data)

                return variables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        variables = _parse_variables(d.pop("variables"))

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        commit_message = d.pop("commitMessage", UNSET)

        _config = d.pop("config", UNSET)
        config: PromptVersionDTOConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = PromptVersionDTOConfig.from_dict(_config)

        created_by = d.pop("createdBy", UNSET)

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

        prompt_version_dto = cls(
            created_at=created_at,
            labels=labels,
            name=name,
            prompt_id=prompt_id,
            type_=type_,
            variables=variables,
            version=version,
            schema=schema,
            commit_message=commit_message,
            config=config,
            created_by=created_by,
            credential_id=credential_id,
            messages=messages,
            model=model,
            params=params,
            text=text,
        )

        return prompt_version_dto
