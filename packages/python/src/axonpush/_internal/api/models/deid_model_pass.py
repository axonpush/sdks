from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeidModelPass")


@_attrs_define
class DeidModelPass:
    """
    Attributes:
        enabled (bool):
        credential_id (str | Unset): A model provider credential; empty uses the first one configured
        model (str | Unset):
    """

    enabled: bool
    credential_id: str | Unset = UNSET
    model: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        credential_id = self.credential_id

        model = self.model

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
            }
        )
        if credential_id is not UNSET:
            field_dict["credentialId"] = credential_id
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        credential_id = d.pop("credentialId", UNSET)

        model = d.pop("model", UNSET)

        deid_model_pass = cls(
            enabled=enabled,
            credential_id=credential_id,
            model=model,
        )

        return deid_model_pass
