from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RunResult")


@_attrs_define
class RunResult:
    """
    Attributes:
        checked_at (datetime.datetime):
        detected (int):
        resolved (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    checked_at: datetime.datetime
    detected: int
    resolved: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        checked_at = self.checked_at.isoformat()

        detected = self.detected

        resolved = self.resolved

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "checkedAt": checked_at,
                "detected": detected,
                "resolved": resolved,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        checked_at = isoparse(d.pop("checkedAt"))

        detected = d.pop("detected")

        resolved = d.pop("resolved")

        schema = d.pop("$schema", UNSET)

        run_result = cls(
            checked_at=checked_at,
            detected=detected,
            resolved=resolved,
            schema=schema,
        )

        return run_result
