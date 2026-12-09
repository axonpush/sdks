from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateCredentialInputBody")


@_attrs_define
class UpdateCredentialInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        api_key (str | Unset):
        base_url (str | Unset):
        default_model (str | Unset):
        embedding_model (str | Unset):
        name (str | Unset):
    """

    schema: str | Unset = UNSET
    api_key: str | Unset = UNSET
    base_url: str | Unset = UNSET
    default_model: str | Unset = UNSET
    embedding_model: str | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        api_key = self.api_key

        base_url = self.base_url

        default_model = self.default_model

        embedding_model = self.embedding_model

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if api_key is not UNSET:
            field_dict["apiKey"] = api_key
        if base_url is not UNSET:
            field_dict["baseUrl"] = base_url
        if default_model is not UNSET:
            field_dict["defaultModel"] = default_model
        if embedding_model is not UNSET:
            field_dict["embeddingModel"] = embedding_model
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        api_key = d.pop("apiKey", UNSET)

        base_url = d.pop("baseUrl", UNSET)

        default_model = d.pop("defaultModel", UNSET)

        embedding_model = d.pop("embeddingModel", UNSET)

        name = d.pop("name", UNSET)

        update_credential_input_body = cls(
            schema=schema,
            api_key=api_key,
            base_url=base_url,
            default_model=default_model,
            embedding_model=embedding_model,
            name=name,
        )

        return update_credential_input_body
