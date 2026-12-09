from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActivityRefName")


@_attrs_define
class ActivityRefName:
    """
    Attributes:
        email (str | Unset):
        name (str | Unset):
        subtitle (str | Unset):
    """

    email: str | Unset = UNSET
    name: str | Unset = UNSET
    subtitle: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        name = self.name

        subtitle = self.subtitle

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if email is not UNSET:
            field_dict["email"] = email
        if name is not UNSET:
            field_dict["name"] = name
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email", UNSET)

        name = d.pop("name", UNSET)

        subtitle = d.pop("subtitle", UNSET)

        activity_ref_name = cls(
            email=email,
            name=name,
            subtitle=subtitle,
        )

        return activity_ref_name
