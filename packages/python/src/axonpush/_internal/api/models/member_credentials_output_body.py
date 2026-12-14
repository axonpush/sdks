from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.member_api_key_dto import MemberAPIKeyDTO


T = TypeVar("T", bound="MemberCredentialsOutputBody")


@_attrs_define
class MemberCredentialsOutputBody:
    """
    Attributes:
        api_keys (list[MemberAPIKeyDTO] | None):
        open_claim_links (int): Unopened one-time key links, voided when the member leaves
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    api_keys: list[MemberAPIKeyDTO] | None
    open_claim_links: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.member_api_key_dto import MemberAPIKeyDTO

        api_keys: list[dict[str, Any]] | None
        if isinstance(self.api_keys, list):
            api_keys = []
            for api_keys_type_0_item_data in self.api_keys:
                api_keys_type_0_item = api_keys_type_0_item_data.to_dict()
                api_keys.append(api_keys_type_0_item)

        else:
            api_keys = self.api_keys

        open_claim_links = self.open_claim_links

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "apiKeys": api_keys,
                "openClaimLinks": open_claim_links,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.member_api_key_dto import MemberAPIKeyDTO

        d = dict(src_dict)

        def _parse_api_keys(data: object) -> list[MemberAPIKeyDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                api_keys_type_0 = []
                _api_keys_type_0 = data
                for api_keys_type_0_item_data in _api_keys_type_0:
                    api_keys_type_0_item = MemberAPIKeyDTO.from_dict(
                        api_keys_type_0_item_data
                    )

                    api_keys_type_0.append(api_keys_type_0_item)

                return api_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MemberAPIKeyDTO] | None, data)

        api_keys = _parse_api_keys(d.pop("apiKeys"))

        open_claim_links = d.pop("openClaimLinks")

        schema = d.pop("$schema", UNSET)

        member_credentials_output_body = cls(
            api_keys=api_keys,
            open_claim_links=open_claim_links,
            schema=schema,
        )

        return member_credentials_output_body
