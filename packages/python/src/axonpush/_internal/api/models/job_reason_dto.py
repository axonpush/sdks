from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JobReasonDTO")


@_attrs_define
class JobReasonDTO:
    """
    Attributes:
        count (int):
        last_seen (str):
        result (str):
        reason (str | Unset):
    """

    count: int
    last_seen: str
    result: str
    reason: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        last_seen = self.last_seen

        result = self.result

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "lastSeen": last_seen,
                "result": result,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        last_seen = d.pop("lastSeen")

        result = d.pop("result")

        reason = d.pop("reason", UNSET)

        job_reason_dto = cls(
            count=count,
            last_seen=last_seen,
            result=result,
            reason=reason,
        )

        return job_reason_dto
