from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConversationDTO")


@_attrs_define
class ConversationDTO:
    """
    Attributes:
        agents (list[str] | None):
        client_name (str):
        conversation_id (str):
        cost_usd (float | None): Null when no call reported or priced a cost
        error_count (int):
        first_seen (str):
        last_seen (str):
        rejected_count (int):
        title (str): The first ask, else the first tool called
        tools (list[str] | None):
        total_tokens (int):
        trace_count (int):
        user_id (str):
        user_name (str):
    """

    agents: list[str] | None
    client_name: str
    conversation_id: str
    cost_usd: float | None
    error_count: int
    first_seen: str
    last_seen: str
    rejected_count: int
    title: str
    tools: list[str] | None
    total_tokens: int
    trace_count: int
    user_id: str
    user_name: str

    def to_dict(self) -> dict[str, Any]:
        agents: list[str] | None
        if isinstance(self.agents, list):
            agents = self.agents

        else:
            agents = self.agents

        client_name = self.client_name

        conversation_id = self.conversation_id

        cost_usd: float | None
        cost_usd = self.cost_usd

        error_count = self.error_count

        first_seen = self.first_seen

        last_seen = self.last_seen

        rejected_count = self.rejected_count

        title = self.title

        tools: list[str] | None
        if isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        total_tokens = self.total_tokens

        trace_count = self.trace_count

        user_id = self.user_id

        user_name = self.user_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agents": agents,
                "clientName": client_name,
                "conversationId": conversation_id,
                "costUsd": cost_usd,
                "errorCount": error_count,
                "firstSeen": first_seen,
                "lastSeen": last_seen,
                "rejectedCount": rejected_count,
                "title": title,
                "tools": tools,
                "totalTokens": total_tokens,
                "traceCount": trace_count,
                "userId": user_id,
                "userName": user_name,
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

        client_name = d.pop("clientName")

        conversation_id = d.pop("conversationId")

        def _parse_cost_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cost_usd = _parse_cost_usd(d.pop("costUsd"))

        error_count = d.pop("errorCount")

        first_seen = d.pop("firstSeen")

        last_seen = d.pop("lastSeen")

        rejected_count = d.pop("rejectedCount")

        title = d.pop("title")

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

        total_tokens = d.pop("totalTokens")

        trace_count = d.pop("traceCount")

        user_id = d.pop("userId")

        user_name = d.pop("userName")

        conversation_dto = cls(
            agents=agents,
            client_name=client_name,
            conversation_id=conversation_id,
            cost_usd=cost_usd,
            error_count=error_count,
            first_seen=first_seen,
            last_seen=last_seen,
            rejected_count=rejected_count,
            title=title,
            tools=tools,
            total_tokens=total_tokens,
            trace_count=trace_count,
            user_id=user_id,
            user_name=user_name,
        )

        return conversation_dto
