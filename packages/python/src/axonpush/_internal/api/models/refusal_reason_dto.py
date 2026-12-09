from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RefusalReasonDTO")


@_attrs_define
class RefusalReasonDTO:
    """
    Attributes:
        agents (list[str] | None):
        count (int):
        last_seen (str):
        reason (str):
        sample_trace_id (str):
        tools (list[str] | None):
    """

    agents: list[str] | None
    count: int
    last_seen: str
    reason: str
    sample_trace_id: str
    tools: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        agents: list[str] | None
        if isinstance(self.agents, list):
            agents = self.agents

        else:
            agents = self.agents

        count = self.count

        last_seen = self.last_seen

        reason = self.reason

        sample_trace_id = self.sample_trace_id

        tools: list[str] | None
        if isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agents": agents,
                "count": count,
                "lastSeen": last_seen,
                "reason": reason,
                "sampleTraceId": sample_trace_id,
                "tools": tools,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_agents(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agents_type_0 = cast(list[str], data)

                return agents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        agents = _parse_agents(d.pop("agents"))

        count = d.pop("count")

        last_seen = d.pop("lastSeen")

        reason = d.pop("reason")

        sample_trace_id = d.pop("sampleTraceId")

        def _parse_tools(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = cast(list[str], data)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        tools = _parse_tools(d.pop("tools"))

        refusal_reason_dto = cls(
            agents=agents,
            count=count,
            last_seen=last_seen,
            reason=reason,
            sample_trace_id=sample_trace_id,
            tools=tools,
        )

        return refusal_reason_dto
