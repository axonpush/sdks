from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.share_dto import ShareDTO


T = TypeVar("T", bound="ListSharesOutputBody")


@_attrs_define
class ListSharesOutputBody:
    """
    Attributes:
        shares (list[ShareDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    shares: list[ShareDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.share_dto import ShareDTO

        shares: list[dict[str, Any]] | None
        if isinstance(self.shares, list):
            shares = []
            for shares_type_0_item_data in self.shares:
                shares_type_0_item = shares_type_0_item_data.to_dict()
                shares.append(shares_type_0_item)

        else:
            shares = self.shares

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shares": shares,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.share_dto import ShareDTO

        d = dict(src_dict)

        def _parse_shares(data: object) -> list[ShareDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shares_type_0 = []
                _shares_type_0 = data
                for shares_type_0_item_data in _shares_type_0:
                    shares_type_0_item = ShareDTO.from_dict(shares_type_0_item_data)

                    shares_type_0.append(shares_type_0_item)

                return shares_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ShareDTO] | None, data)

        shares = _parse_shares(d.pop("shares"))

        schema = d.pop("$schema", UNSET)

        list_shares_output_body = cls(
            shares=shares,
            schema=schema,
        )

        return list_shares_output_body
