from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prompt_version_body import PromptVersionBody


T = TypeVar("T", bound="CreatePromptInputBody")


@_attrs_define
class CreatePromptInputBody:
    """
    Attributes:
        name (str): Letters, digits, dot, underscore, hyphen and slash
        version (PromptVersionBody):
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        labels (list[str] | None | Unset): Labels to point at the first version
        tags (list[str] | None | Unset):
    """

    name: str
    version: PromptVersionBody
    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    labels: list[str] | None | Unset = UNSET
    tags: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.prompt_version_body import PromptVersionBody

        name = self.name

        version = self.version.to_dict()

        schema = self.schema

        description = self.description

        labels: list[str] | None | Unset
        if isinstance(self.labels, Unset):
            labels = UNSET
        elif isinstance(self.labels, list):
            labels = self.labels

        else:
            labels = self.labels

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if labels is not UNSET:
            field_dict["labels"] = labels
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prompt_version_body import PromptVersionBody

        d = dict(src_dict)
        name = d.pop("name")

        version = PromptVersionBody.from_dict(d.pop("version"))

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        def _parse_labels(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                labels_type_0 = cast(list[str], data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        labels = _parse_labels(d.pop("labels", UNSET))

        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        create_prompt_input_body = cls(
            name=name,
            version=version,
            schema=schema,
            description=description,
            labels=labels,
            tags=tags,
        )

        return create_prompt_input_body
