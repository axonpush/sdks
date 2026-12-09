from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceCategoryCountsBody")


@_attrs_define
class TraceCategoryCountsBody:
    """
    Attributes:
        agent (int):
        all_ (int):
        application (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    agent: int
    all_: int
    application: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent

        all_ = self.all_

        application = self.application

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
                "all": all_,
                "application": application,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = d.pop("agent")

        all_ = d.pop("all")

        application = d.pop("application")

        schema = d.pop("$schema", UNSET)

        trace_category_counts_body = cls(
            agent=agent,
            all_=all_,
            application=application,
            schema=schema,
        )

        return trace_category_counts_body
