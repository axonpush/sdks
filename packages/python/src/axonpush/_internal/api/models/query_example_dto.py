from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QueryExampleDTO")


@_attrs_define
class QueryExampleDTO:
    """
    Attributes:
        sql (str):
        title (str):
    """

    sql: str
    title: str

    def to_dict(self) -> dict[str, Any]:
        sql = self.sql

        title = self.title

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sql": sql,
                "title": title,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sql = d.pop("sql")

        title = d.pop("title")

        query_example_dto = cls(
            sql=sql,
            title=title,
        )

        return query_example_dto
