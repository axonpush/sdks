from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdminActivationByType")


@_attrs_define
class AdminActivationByType:
    """
    Attributes:
        account_type (str): agency, company, individual, other; empty when not answered
    """

    account_type: str

    def to_dict(self) -> dict[str, Any]:
        account_type = self.account_type

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "accountType": account_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_type = d.pop("accountType")

        admin_activation_by_type = cls(
            account_type=account_type,
        )

        return admin_activation_by_type
