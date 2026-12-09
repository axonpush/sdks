from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.llm_credential_dto import LLMCredentialDTO


T = TypeVar("T", bound="CredentialsOutputBody")


@_attrs_define
class CredentialsOutputBody:
    """
    Attributes:
        available (bool):
        credentials (list[LLMCredentialDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    available: bool
    credentials: list[LLMCredentialDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.llm_credential_dto import LLMCredentialDTO

        available = self.available

        credentials: list[dict[str, Any]] | None
        if isinstance(self.credentials, list):
            credentials = []
            for credentials_type_0_item_data in self.credentials:
                credentials_type_0_item = credentials_type_0_item_data.to_dict()
                credentials.append(credentials_type_0_item)

        else:
            credentials = self.credentials

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "available": available,
                "credentials": credentials,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.llm_credential_dto import LLMCredentialDTO

        d = dict(src_dict)
        available = d.pop("available")

        def _parse_credentials(data: object) -> list[LLMCredentialDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                credentials_type_0 = []
                _credentials_type_0 = data
                for credentials_type_0_item_data in _credentials_type_0:
                    credentials_type_0_item = LLMCredentialDTO.from_dict(
                        credentials_type_0_item_data
                    )

                    credentials_type_0.append(credentials_type_0_item)

                return credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LLMCredentialDTO] | None, data)

        credentials = _parse_credentials(d.pop("credentials"))

        schema = d.pop("$schema", UNSET)

        credentials_output_body = cls(
            available=available,
            credentials=credentials,
            schema=schema,
        )

        return credentials_output_body
