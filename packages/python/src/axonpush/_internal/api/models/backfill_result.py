from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BackfillResult")


@_attrs_define
class BackfillResult:
    """
    Attributes:
        done (bool):
        scanned (int):
        unchanged (int):
        unpriced (int): Model calls whose model has no price yet
        updated (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
        next_cursor (str | Unset):
    """

    done: bool
    scanned: int
    unchanged: int
    unpriced: int
    updated: int
    schema: str | Unset = UNSET
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        done = self.done

        scanned = self.scanned

        unchanged = self.unchanged

        unpriced = self.unpriced

        updated = self.updated

        schema = self.schema

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "done": done,
                "scanned": scanned,
                "unchanged": unchanged,
                "unpriced": unpriced,
                "updated": updated,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        done = d.pop("done")

        scanned = d.pop("scanned")

        unchanged = d.pop("unchanged")

        unpriced = d.pop("unpriced")

        updated = d.pop("updated")

        schema = d.pop("$schema", UNSET)

        next_cursor = d.pop("nextCursor", UNSET)

        backfill_result = cls(
            done=done,
            scanned=scanned,
            unchanged=unchanged,
            unpriced=unpriced,
            updated=updated,
            schema=schema,
            next_cursor=next_cursor,
        )

        return backfill_result
