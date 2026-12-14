from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_summary_dto import TraceSummaryDTO


T = TypeVar("T", bound="ConversationDetailDTO")


@_attrs_define
class ConversationDetailDTO:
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
        traces (list[TraceSummaryDTO] | None):
        user_id (str):
        user_name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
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
    traces: list[TraceSummaryDTO] | None
    user_id: str
    user_name: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.trace_summary_dto import TraceSummaryDTO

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

        traces: list[dict[str, Any]] | None
        if isinstance(self.traces, list):
            traces = []
            for traces_type_0_item_data in self.traces:
                traces_type_0_item = traces_type_0_item_data.to_dict()
                traces.append(traces_type_0_item)

        else:
            traces = self.traces

        user_id = self.user_id

        user_name = self.user_name

        schema = self.schema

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
                "traces": traces,
                "userId": user_id,
                "userName": user_name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_summary_dto import TraceSummaryDTO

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

        def _parse_traces(data: object) -> list[TraceSummaryDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                traces_type_0 = []
                _traces_type_0 = data
                for traces_type_0_item_data in _traces_type_0:
                    traces_type_0_item = TraceSummaryDTO.from_dict(
                        traces_type_0_item_data
                    )

                    traces_type_0.append(traces_type_0_item)

                return traces_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TraceSummaryDTO] | None, data)

        traces = _parse_traces(d.pop("traces"))

        user_id = d.pop("userId")

        user_name = d.pop("userName")

        schema = d.pop("$schema", UNSET)

        conversation_detail_dto = cls(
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
            traces=traces,
            user_id=user_id,
            user_name=user_name,
            schema=schema,
        )

        return conversation_detail_dto
