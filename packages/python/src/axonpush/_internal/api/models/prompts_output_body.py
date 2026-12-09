from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prompt_dto import PromptDTO


T = TypeVar("T", bound="PromptsOutputBody")


@_attrs_define
class PromptsOutputBody:
    """
    Attributes:
        prompts (list[PromptDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    prompts: list[PromptDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.prompt_dto import PromptDTO

        prompts: list[dict[str, Any]] | None
        if isinstance(self.prompts, list):
            prompts = []
            for prompts_type_0_item_data in self.prompts:
                prompts_type_0_item = prompts_type_0_item_data.to_dict()
                prompts.append(prompts_type_0_item)

        else:
            prompts = self.prompts

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "prompts": prompts,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prompt_dto import PromptDTO

        d = dict(src_dict)

        def _parse_prompts(data: object) -> list[PromptDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prompts_type_0 = []
                _prompts_type_0 = data
                for prompts_type_0_item_data in _prompts_type_0:
                    prompts_type_0_item = PromptDTO.from_dict(prompts_type_0_item_data)

                    prompts_type_0.append(prompts_type_0_item)

                return prompts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PromptDTO] | None, data)

        prompts = _parse_prompts(d.pop("prompts"))

        schema = d.pop("$schema", UNSET)

        prompts_output_body = cls(
            prompts=prompts,
            schema=schema,
        )

        return prompts_output_body
