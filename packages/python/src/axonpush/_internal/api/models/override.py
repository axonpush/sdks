from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.price import Price


T = TypeVar("T", bound="Override")


@_attrs_define
class Override:
    """
    Attributes:
        id (str):
        model_pattern (str):
        price (Price):
        updated_at (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
        note (str | Unset):
        provider (str | Unset):
        updated_by (str | Unset):
    """

    id: str
    model_pattern: str
    price: Price
    updated_at: datetime.datetime
    schema: str | Unset = UNSET
    note: str | Unset = UNSET
    provider: str | Unset = UNSET
    updated_by: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.price import Price

        id = self.id

        model_pattern = self.model_pattern

        price = self.price.to_dict()

        updated_at = self.updated_at.isoformat()

        schema = self.schema

        note = self.note

        provider = self.provider

        updated_by = self.updated_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "modelPattern": model_pattern,
                "price": price,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if note is not UNSET:
            field_dict["note"] = note
        if provider is not UNSET:
            field_dict["provider"] = provider
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price import Price

        d = dict(src_dict)
        id = d.pop("id")

        model_pattern = d.pop("modelPattern")

        price = Price.from_dict(d.pop("price"))

        updated_at = isoparse(d.pop("updatedAt"))

        schema = d.pop("$schema", UNSET)

        note = d.pop("note", UNSET)

        provider = d.pop("provider", UNSET)

        updated_by = d.pop("updatedBy", UNSET)

        override = cls(
            id=id,
            model_pattern=model_pattern,
            price=price,
            updated_at=updated_at,
            schema=schema,
            note=note,
            provider=provider,
            updated_by=updated_by,
        )

        return override
