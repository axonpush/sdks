from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentPublisher")


@_attrs_define
class DeploymentPublisher:
    """
    Attributes:
        key_id (str):
        name (str):
    """

    key_id: str
    name: str

    def to_dict(self) -> dict[str, Any]:
        key_id = self.key_id

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key_id": key_id,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key_id = d.pop("key_id")

        name = d.pop("name")

        deployment_publisher = cls(
            key_id=key_id,
            name=name,
        )

        return deployment_publisher
