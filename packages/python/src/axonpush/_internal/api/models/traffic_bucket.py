from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TrafficBucket")


@_attrs_define
class TrafficBucket:
    """
    Attributes:
        failed (int):
        p_95_ms (float):
        requests (int):
        start (str):
    """

    failed: int
    p_95_ms: float
    requests: int
    start: str

    def to_dict(self) -> dict[str, Any]:
        failed = self.failed

        p_95_ms = self.p_95_ms

        requests = self.requests

        start = self.start

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "failed": failed,
                "p95Ms": p_95_ms,
                "requests": requests,
                "start": start,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        failed = d.pop("failed")

        p_95_ms = d.pop("p95Ms")

        requests = d.pop("requests")

        start = d.pop("start")

        traffic_bucket = cls(
            failed=failed,
            p_95_ms=p_95_ms,
            requests=requests,
            start=start,
        )

        return traffic_bucket
