from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.share_dto import ShareDTO


T = TypeVar("T", bound="CreateShareOutputBody")


@_attrs_define
class CreateShareOutputBody:
    """
    Attributes:
        share (ShareDTO):
        token (str): Shown once; only its hash is stored
        schema (str | Unset): A URL to the JSON Schema for this object.
        url (str | Unset):
    """

    share: ShareDTO
    token: str
    schema: str | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.share_dto import ShareDTO

        share = self.share.to_dict()

        token = self.token

        schema = self.schema

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "share": share,
                "token": token,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.share_dto import ShareDTO

        d = dict(src_dict)
        share = ShareDTO.from_dict(d.pop("share"))

        token = d.pop("token")

        schema = d.pop("$schema", UNSET)

        url = d.pop("url", UNSET)

        create_share_output_body = cls(
            share=share,
            token=token,
            schema=schema,
            url=url,
        )

        return create_share_output_body
