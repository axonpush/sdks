from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RegistryInfo")


@_attrs_define
class RegistryInfo:
    """
    Attributes:
        model_count (int):
        source (str):
        version (str):
        attempted_at (str | Unset):
        last_error (str | Unset): The last sync failure, when the latest attempt failed
        synced_at (str | Unset): When the registry was last synced; empty while the vendored snapshot is served
    """

    model_count: int
    source: str
    version: str
    attempted_at: str | Unset = UNSET
    last_error: str | Unset = UNSET
    synced_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        model_count = self.model_count

        source = self.source

        version = self.version

        attempted_at = self.attempted_at

        last_error = self.last_error

        synced_at = self.synced_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "modelCount": model_count,
                "source": source,
                "version": version,
            }
        )
        if attempted_at is not UNSET:
            field_dict["attemptedAt"] = attempted_at
        if last_error is not UNSET:
            field_dict["lastError"] = last_error
        if synced_at is not UNSET:
            field_dict["syncedAt"] = synced_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        model_count = d.pop("modelCount")

        source = d.pop("source")

        version = d.pop("version")

        attempted_at = d.pop("attemptedAt", UNSET)

        last_error = d.pop("lastError", UNSET)

        synced_at = d.pop("syncedAt", UNSET)

        registry_info = cls(
            model_count=model_count,
            source=source,
            version=version,
            attempted_at=attempted_at,
            last_error=last_error,
            synced_at=synced_at,
        )

        return registry_info
