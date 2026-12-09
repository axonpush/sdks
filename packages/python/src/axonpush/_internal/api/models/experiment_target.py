from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.experiment_target_kind import ExperimentTargetKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage
    from ..models.experiment_target_headers import ExperimentTargetHeaders
    from ..models.model_params import ModelParams


T = TypeVar("T", bound="ExperimentTarget")


@_attrs_define
class ExperimentTarget:
    """
    Attributes:
        kind (ExperimentTargetKind):
        credential_id (str | Unset):
        header_names (list[str] | None | Unset):
        headers (ExperimentTargetHeaders | Unset): Write-only, e.g. an Authorization header
        messages (list[ChatMessage] | None | Unset):
        model (str | Unset):
        params (ModelParams | Unset):
        prompt_label (str | Unset):
        prompt_name (str | Unset):
        prompt_version (int | Unset):
        url (str | Unset):
    """

    kind: ExperimentTargetKind
    credential_id: str | Unset = UNSET
    header_names: list[str] | None | Unset = UNSET
    headers: ExperimentTargetHeaders | Unset = UNSET
    messages: list[ChatMessage] | None | Unset = UNSET
    model: str | Unset = UNSET
    params: ModelParams | Unset = UNSET
    prompt_label: str | Unset = UNSET
    prompt_name: str | Unset = UNSET
    prompt_version: int | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage
        from ..models.experiment_target_headers import ExperimentTargetHeaders
        from ..models.model_params import ModelParams

        kind = self.kind.value

        credential_id = self.credential_id

        header_names: list[str] | None | Unset
        if isinstance(self.header_names, Unset):
            header_names = UNSET
        elif isinstance(self.header_names, list):
            header_names = self.header_names

        else:
            header_names = self.header_names

        headers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.headers, Unset):
            headers = self.headers.to_dict()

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

        prompt_label = self.prompt_label

        prompt_name = self.prompt_name

        prompt_version = self.prompt_version

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if credential_id is not UNSET:
            field_dict["credentialId"] = credential_id
        if header_names is not UNSET:
            field_dict["headerNames"] = header_names
        if headers is not UNSET:
            field_dict["headers"] = headers
        if messages is not UNSET:
            field_dict["messages"] = messages
        if model is not UNSET:
            field_dict["model"] = model
        if params is not UNSET:
            field_dict["params"] = params
        if prompt_label is not UNSET:
            field_dict["promptLabel"] = prompt_label
        if prompt_name is not UNSET:
            field_dict["promptName"] = prompt_name
        if prompt_version is not UNSET:
            field_dict["promptVersion"] = prompt_version
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_message import ChatMessage
        from ..models.experiment_target_headers import ExperimentTargetHeaders
        from ..models.model_params import ModelParams

        d = dict(src_dict)
        kind = ExperimentTargetKind(d.pop("kind"))

        credential_id = d.pop("credentialId", UNSET)

        def _parse_header_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                header_names_type_0 = cast(list[str], data)

                return header_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        header_names = _parse_header_names(d.pop("headerNames", UNSET))

        _headers = d.pop("headers", UNSET)
        headers: ExperimentTargetHeaders | Unset
        if isinstance(_headers, Unset):
            headers = UNSET
        else:
            headers = ExperimentTargetHeaders.from_dict(_headers)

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

        prompt_label = d.pop("promptLabel", UNSET)

        prompt_name = d.pop("promptName", UNSET)

        prompt_version = d.pop("promptVersion", UNSET)

        url = d.pop("url", UNSET)

        experiment_target = cls(
            kind=kind,
            credential_id=credential_id,
            header_names=header_names,
            headers=headers,
            messages=messages,
            model=model,
            params=params,
            prompt_label=prompt_label,
            prompt_name=prompt_name,
            prompt_version=prompt_version,
            url=url,
        )

        return experiment_target
