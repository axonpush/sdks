from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PromptVersion")


@_attrs_define
class PromptVersion:
    """
    Attributes:
        first_seen (datetime.datetime):
        name (str):
        version (str):
    """

    first_seen: datetime.datetime
    name: str
    version: str

    def to_dict(self) -> dict[str, Any]:
        first_seen = self.first_seen.isoformat()

        name = self.name

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "firstSeen": first_seen,
                "name": name,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        first_seen = isoparse(d.pop("firstSeen"))

        name = d.pop("name")

        version = d.pop("version")

        prompt_version = cls(
            first_seen=first_seen,
            name=name,
            version=version,
        )

        return prompt_version
