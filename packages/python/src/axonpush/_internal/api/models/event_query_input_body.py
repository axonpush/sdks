from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EventQueryInputBody")


@_attrs_define
class EventQueryInputBody:
    """
    Attributes:
        query (str): SQL query
        since (str): Required window start (RFC3339)
        until (str): Required window end (RFC3339)
        schema (str | Unset): A URL to the JSON Schema for this object.
        limit (int | Unset): Maximum rows (default 1000, maximum 10000)
    """

    query: str
    since: str
    until: str
    schema: str | Unset = UNSET
    limit: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        since = self.since

        until = self.until

        schema = self.schema

        limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "query": query,
                "since": since,
                "until": until,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query = d.pop("query")

        since = d.pop("since")

        until = d.pop("until")

        schema = d.pop("$schema", UNSET)

        limit = d.pop("limit", UNSET)

        event_query_input_body = cls(
            query=query,
            since=since,
            until=until,
            schema=schema,
            limit=limit,
        )

        return event_query_input_body
