from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_credential_input_body_provider import (
    CreateCredentialInputBodyProvider,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateCredentialInputBody")


@_attrs_define
class CreateCredentialInputBody:
    """
    Attributes:
        api_key (str): Stored encrypted and never returned. May be empty for keyless OpenAI-compatible servers.
        name (str):
        provider (CreateCredentialInputBodyProvider):
        schema (str | Unset): A URL to the JSON Schema for this object.
        base_url (str | Unset): Required for openai_compatible; optional proxy for the others
        default_model (str | Unset):
        embedding_model (str | Unset): Set to use this key for topic clustering; OpenAI and OpenAI-compatible only
    """

    api_key: str
    name: str
    provider: CreateCredentialInputBodyProvider
    schema: str | Unset = UNSET
    base_url: str | Unset = UNSET
    default_model: str | Unset = UNSET
    embedding_model: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        name = self.name

        provider = self.provider.value

        schema = self.schema

        base_url = self.base_url

        default_model = self.default_model

        embedding_model = self.embedding_model

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "apiKey": api_key,
                "name": name,
                "provider": provider,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if base_url is not UNSET:
            field_dict["baseUrl"] = base_url
        if default_model is not UNSET:
            field_dict["defaultModel"] = default_model
        if embedding_model is not UNSET:
            field_dict["embeddingModel"] = embedding_model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_key = d.pop("apiKey")

        name = d.pop("name")

        provider = CreateCredentialInputBodyProvider(d.pop("provider"))

        schema = d.pop("$schema", UNSET)

        base_url = d.pop("baseUrl", UNSET)

        default_model = d.pop("defaultModel", UNSET)

        embedding_model = d.pop("embeddingModel", UNSET)

        create_credential_input_body = cls(
            api_key=api_key,
            name=name,
            provider=provider,
            schema=schema,
            base_url=base_url,
            default_model=default_model,
            embedding_model=embedding_model,
        )

        return create_credential_input_body
