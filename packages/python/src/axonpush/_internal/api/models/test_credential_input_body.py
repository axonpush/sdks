from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TestCredentialInputBody")


@_attrs_define
class TestCredentialInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        model (str | Unset): Defaults to the credential's default model
    """

    schema: str | Unset = UNSET
    model: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        model = self.model

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        model = d.pop("model", UNSET)

        test_credential_input_body = cls(
            schema=schema,
            model=model,
        )

        return test_credential_input_body
