from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.run_topics_input_body_source import RunTopicsInputBodySource
from ..types import UNSET, Unset

T = TypeVar("T", bound="RunTopicsInputBody")


@_attrs_define
class RunTopicsInputBody:
    """
    Attributes:
        source (RunTopicsInputBodySource):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    source: RunTopicsInputBodySource
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source = self.source.value

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source": source,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = RunTopicsInputBodySource(d.pop("source"))

        schema = d.pop("$schema", UNSET)

        run_topics_input_body = cls(
            source=source,
            schema=schema,
        )

        return run_topics_input_body
