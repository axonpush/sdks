from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_message import ChatMessage
    from ..models.judge_config_variables import JudgeConfigVariables
    from ..models.judge_output import JudgeOutput
    from ..models.model_params import ModelParams


T = TypeVar("T", bound="JudgeConfig")


@_attrs_define
class JudgeConfig:
    """
    Attributes:
        credential_id (str):
        messages (list[ChatMessage] | None):
        output (JudgeOutput):
        model (str | Unset):
        params (ModelParams | Unset):
        variables (JudgeConfigVariables | Unset): Template variable to expression, e.g. {"answer": "output"}. Unmapped
            variables read the field of the same name.
    """

    credential_id: str
    messages: list[ChatMessage] | None
    output: JudgeOutput
    model: str | Unset = UNSET
    params: ModelParams | Unset = UNSET
    variables: JudgeConfigVariables | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.chat_message import ChatMessage
        from ..models.judge_config_variables import JudgeConfigVariables
        from ..models.judge_output import JudgeOutput
        from ..models.model_params import ModelParams

        credential_id = self.credential_id

        messages: list[dict[str, Any]] | None
        if isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)

        else:
            messages = self.messages

        output = self.output.to_dict()

        model = self.model

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "credentialId": credential_id,
                "messages": messages,
                "output": output,
            }
        )
        if model is not UNSET:
            field_dict["model"] = model
        if params is not UNSET:
            field_dict["params"] = params
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_message import ChatMessage
        from ..models.judge_config_variables import JudgeConfigVariables
        from ..models.judge_output import JudgeOutput
        from ..models.model_params import ModelParams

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

        output = JudgeOutput.from_dict(d.pop("output"))

        model = d.pop("model", UNSET)

        _params = d.pop("params", UNSET)
        params: ModelParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ModelParams.from_dict(_params)

        _variables = d.pop("variables", UNSET)
        variables: JudgeConfigVariables | Unset
        if isinstance(_variables, Unset):
            variables = UNSET
        else:
            variables = JudgeConfigVariables.from_dict(_variables)

        judge_config = cls(
            credential_id=credential_id,
            messages=messages,
            output=output,
            model=model,
            params=params,
            variables=variables,
        )

        return judge_config
