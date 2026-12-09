from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.llm_credential_dto_provider import LLMCredentialDTOProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="LLMCredentialDTO")


@_attrs_define
class LLMCredentialDTO:
    """
    Attributes:
        created_at (str):
        id (str):
        key_hint (str): Last four characters of the key
        name (str):
        provider (LLMCredentialDTOProvider):
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        base_url (str | Unset):
        default_model (str | Unset):
        embedding_model (str | Unset): Used for topic clustering; empty means this key is not used for embeddings
        last_used_at (str | Unset):
    """

    created_at: str
    id: str
    key_hint: str
    name: str
    provider: LLMCredentialDTOProvider
    updated_at: str
    schema: str | Unset = UNSET
    base_url: str | Unset = UNSET
    default_model: str | Unset = UNSET
    embedding_model: str | Unset = UNSET
    last_used_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        id = self.id

        key_hint = self.key_hint

        name = self.name

        provider = self.provider.value

        updated_at = self.updated_at

        schema = self.schema

        base_url = self.base_url

        default_model = self.default_model

        embedding_model = self.embedding_model

        last_used_at = self.last_used_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "id": id,
                "keyHint": key_hint,
                "name": name,
                "provider": provider,
                "updatedAt": updated_at,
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
        if last_used_at is not UNSET:
            field_dict["lastUsedAt"] = last_used_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("createdAt")

        id = d.pop("id")

        key_hint = d.pop("keyHint")

        name = d.pop("name")

        provider = LLMCredentialDTOProvider(d.pop("provider"))

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        base_url = d.pop("baseUrl", UNSET)

        default_model = d.pop("defaultModel", UNSET)

        embedding_model = d.pop("embeddingModel", UNSET)

        last_used_at = d.pop("lastUsedAt", UNSET)

        llm_credential_dto = cls(
            created_at=created_at,
            id=id,
            key_hint=key_hint,
            name=name,
            provider=provider,
            updated_at=updated_at,
            schema=schema,
            base_url=base_url,
            default_model=default_model,
            embedding_model=embedding_model,
            last_used_at=last_used_at,
        )

        return llm_credential_dto
