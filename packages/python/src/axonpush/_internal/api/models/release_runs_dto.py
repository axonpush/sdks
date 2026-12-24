from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReleaseRunsDTO")


@_attrs_define
class ReleaseRunsDTO:
    """
    Attributes:
        count (int):
        failed (int):
        p_95_ms (float):
    """

    count: int
    failed: int
    p_95_ms: float

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        failed = self.failed

        p_95_ms = self.p_95_ms

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "failed": failed,
                "p95Ms": p_95_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        failed = d.pop("failed")

        p_95_ms = d.pop("p95Ms")

        release_runs_dto = cls(
            count=count,
            failed=failed,
            p_95_ms=p_95_ms,
        )

        return release_runs_dto
