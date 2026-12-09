from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BackfillBody")


@_attrs_define
class BackfillBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        cursor (str | Unset): nextCursor from the previous call
        since (str | Unset): Window start (RFC3339); defaults to 30 days ago
        until (str | Unset): Window end (RFC3339); defaults to now
    """

    schema: str | Unset = UNSET
    cursor: str | Unset = UNSET
    since: str | Unset = UNSET
    until: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        cursor = self.cursor

        since = self.since

        until = self.until

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if since is not UNSET:
            field_dict["since"] = since
        if until is not UNSET:
            field_dict["until"] = until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        cursor = d.pop("cursor", UNSET)

        since = d.pop("since", UNSET)

        until = d.pop("until", UNSET)

        backfill_body = cls(
            schema=schema,
            cursor=cursor,
            since=since,
            until=until,
        )

        return backfill_body
