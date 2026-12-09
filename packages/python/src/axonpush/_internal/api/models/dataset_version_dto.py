from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetVersionDTO")


@_attrs_define
class DatasetVersionDTO:
    """
    Attributes:
        created_at (str):
        item_count (int):
        note (str):
        version (int):
        created_by (str | Unset):
    """

    created_at: str
    item_count: int
    note: str
    version: int
    created_by: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        item_count = self.item_count

        note = self.note

        version = self.version

        created_by = self.created_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "itemCount": item_count,
                "note": note,
                "version": version,
            }
        )
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("createdAt")

        item_count = d.pop("itemCount")

        note = d.pop("note")

        version = d.pop("version")

        created_by = d.pop("createdBy", UNSET)

        dataset_version_dto = cls(
            created_at=created_at,
            item_count=item_count,
            note=note,
            version=version,
            created_by=created_by,
        )

        return dataset_version_dto
