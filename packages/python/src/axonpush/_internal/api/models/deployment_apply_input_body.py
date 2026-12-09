from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentApplyInputBody")


@_attrs_define
class DeploymentApplyInputBody:
    """
    Attributes:
        source (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        expected_active_version_id (str | Unset):
        publisher_key_id (str | Unset): For facts-only contracts, use a key_id from preview instead of runtime_id.
        runtime_id (str | Unset):
    """

    source: str
    schema: str | Unset = UNSET
    expected_active_version_id: str | Unset = UNSET
    publisher_key_id: str | Unset = UNSET
    runtime_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        schema = self.schema

        expected_active_version_id = self.expected_active_version_id

        publisher_key_id = self.publisher_key_id

        runtime_id = self.runtime_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source": source,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if expected_active_version_id is not UNSET:
            field_dict["expected_active_version_id"] = expected_active_version_id
        if publisher_key_id is not UNSET:
            field_dict["publisher_key_id"] = publisher_key_id
        if runtime_id is not UNSET:
            field_dict["runtime_id"] = runtime_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = d.pop("source")

        schema = d.pop("$schema", UNSET)

        expected_active_version_id = d.pop("expected_active_version_id", UNSET)

        publisher_key_id = d.pop("publisher_key_id", UNSET)

        runtime_id = d.pop("runtime_id", UNSET)

        deployment_apply_input_body = cls(
            source=source,
            schema=schema,
            expected_active_version_id=expected_active_version_id,
            publisher_key_id=publisher_key_id,
            runtime_id=runtime_id,
        )

        return deployment_apply_input_body
