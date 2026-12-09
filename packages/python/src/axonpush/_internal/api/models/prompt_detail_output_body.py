from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prompt_dto import PromptDTO
    from ..models.prompt_version_dto import PromptVersionDTO


T = TypeVar("T", bound="PromptDetailOutputBody")


@_attrs_define
class PromptDetailOutputBody:
    """
    Attributes:
        prompt (PromptDTO):
        versions (list[PromptVersionDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    prompt: PromptDTO
    versions: list[PromptVersionDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.prompt_dto import PromptDTO
        from ..models.prompt_version_dto import PromptVersionDTO

        prompt = self.prompt.to_dict()

        versions: list[dict[str, Any]] | None
        if isinstance(self.versions, list):
            versions = []
            for versions_type_0_item_data in self.versions:
                versions_type_0_item = versions_type_0_item_data.to_dict()
                versions.append(versions_type_0_item)

        else:
            versions = self.versions

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "prompt": prompt,
                "versions": versions,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prompt_dto import PromptDTO
        from ..models.prompt_version_dto import PromptVersionDTO

        d = dict(src_dict)
        prompt = PromptDTO.from_dict(d.pop("prompt"))

        def _parse_versions(data: object) -> list[PromptVersionDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                versions_type_0 = []
                _versions_type_0 = data
                for versions_type_0_item_data in _versions_type_0:
                    versions_type_0_item = PromptVersionDTO.from_dict(
                        versions_type_0_item_data
                    )

                    versions_type_0.append(versions_type_0_item)

                return versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PromptVersionDTO] | None, data)

        versions = _parse_versions(d.pop("versions"))

        schema = d.pop("$schema", UNSET)

        prompt_detail_output_body = cls(
            prompt=prompt,
            versions=versions,
            schema=schema,
        )

        return prompt_detail_output_body
