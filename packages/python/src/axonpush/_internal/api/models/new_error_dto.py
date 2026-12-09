from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NewErrorDTO")


@_attrs_define
class NewErrorDTO:
    """
    Attributes:
        count (int):
        error_type (str):
        first_seen (str):
        last_seen (str):
        message (str):
        sample_trace_id (str):
        agent (str | Unset):
        tool (str | Unset):
    """

    count: int
    error_type: str
    first_seen: str
    last_seen: str
    message: str
    sample_trace_id: str
    agent: str | Unset = UNSET
    tool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        error_type = self.error_type

        first_seen = self.first_seen

        last_seen = self.last_seen

        message = self.message

        sample_trace_id = self.sample_trace_id

        agent = self.agent

        tool = self.tool

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "errorType": error_type,
                "firstSeen": first_seen,
                "lastSeen": last_seen,
                "message": message,
                "sampleTraceId": sample_trace_id,
            }
        )
        if agent is not UNSET:
            field_dict["agent"] = agent
        if tool is not UNSET:
            field_dict["tool"] = tool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        error_type = d.pop("errorType")

        first_seen = d.pop("firstSeen")

        last_seen = d.pop("lastSeen")

        message = d.pop("message")

        sample_trace_id = d.pop("sampleTraceId")

        agent = d.pop("agent", UNSET)

        tool = d.pop("tool", UNSET)

        new_error_dto = cls(
            count=count,
            error_type=error_type,
            first_seen=first_seen,
            last_seen=last_seen,
            message=message,
            sample_trace_id=sample_trace_id,
            agent=agent,
            tool=tool,
        )

        return new_error_dto
