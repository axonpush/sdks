from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_organization_input_body_account_type import (
    CreateOrganizationInputBodyAccountType,
)
from ..models.create_organization_input_body_client_count_band import (
    CreateOrganizationInputBodyClientCountBand,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateOrganizationInputBody")


@_attrs_define
class CreateOrganizationInputBody:
    """
    Attributes:
        name (str):
        slug (str): URL name: lowercase letters, digits and single hyphens
        schema (str | Unset): A URL to the JSON Schema for this object.
        account_type (CreateOrganizationInputBodyAccountType | Unset): Onboarding answer: what kind of team this is
        client_count_band (CreateOrganizationInputBodyClientCountBand | Unset): How many clients an agency serves; only
            with accountType agency
        description (str | Unset):
    """

    name: str
    slug: str
    schema: str | Unset = UNSET
    account_type: CreateOrganizationInputBodyAccountType | Unset = UNSET
    client_count_band: CreateOrganizationInputBodyClientCountBand | Unset = UNSET
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        slug = self.slug

        schema = self.schema

        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type.value

        client_count_band: str | Unset = UNSET
        if not isinstance(self.client_count_band, Unset):
            client_count_band = self.client_count_band.value

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "slug": slug,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if client_count_band is not UNSET:
            field_dict["clientCountBand"] = client_count_band
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        slug = d.pop("slug")

        schema = d.pop("$schema", UNSET)

        _account_type = d.pop("accountType", UNSET)
        account_type: CreateOrganizationInputBodyAccountType | Unset
        if isinstance(_account_type, Unset):
            account_type = UNSET
        else:
            account_type = CreateOrganizationInputBodyAccountType(_account_type)

        _client_count_band = d.pop("clientCountBand", UNSET)
        client_count_band: CreateOrganizationInputBodyClientCountBand | Unset
        if isinstance(_client_count_band, Unset):
            client_count_band = UNSET
        else:
            client_count_band = CreateOrganizationInputBodyClientCountBand(
                _client_count_band
            )

        description = d.pop("description", UNSET)

        create_organization_input_body = cls(
            name=name,
            slug=slug,
            schema=schema,
            account_type=account_type,
            client_count_band=client_count_band,
            description=description,
        )

        return create_organization_input_body
