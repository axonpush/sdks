from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SpanRowDTO")


@_attrs_define
class SpanRowDTO:
    """
    Attributes:
        agent_name (str):
        client_name (str):
        conversation_id (str):
        cost_usd (float | None): Null when the call's cost is unknown
        duration_ms (float):
        input_preview (str):
        kind (str):
        model (str):
        name (str):
        occurred_at (str):
        output_preview (str):
        provider (str):
        rejected (bool):
        span_id (str):
        status (str):
        tokens (int):
        tool_name (str):
        trace_id (str):
        user_id (str):
    """

    agent_name: str
    client_name: str
    conversation_id: str
    cost_usd: float | None
    duration_ms: float
    input_preview: str
    kind: str
    model: str
    name: str
    occurred_at: str
    output_preview: str
    provider: str
    rejected: bool
    span_id: str
    status: str
    tokens: int
    tool_name: str
    trace_id: str
    user_id: str

    def to_dict(self) -> dict[str, Any]:
        agent_name = self.agent_name

        client_name = self.client_name

        conversation_id = self.conversation_id

        cost_usd: float | None
        cost_usd = self.cost_usd

        duration_ms = self.duration_ms

        input_preview = self.input_preview

        kind = self.kind

        model = self.model

        name = self.name

        occurred_at = self.occurred_at

        output_preview = self.output_preview

        provider = self.provider

        rejected = self.rejected

        span_id = self.span_id

        status = self.status

        tokens = self.tokens

        tool_name = self.tool_name

        trace_id = self.trace_id

        user_id = self.user_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agentName": agent_name,
                "clientName": client_name,
                "conversationId": conversation_id,
                "costUsd": cost_usd,
                "durationMs": duration_ms,
                "inputPreview": input_preview,
                "kind": kind,
                "model": model,
                "name": name,
                "occurredAt": occurred_at,
                "outputPreview": output_preview,
                "provider": provider,
                "rejected": rejected,
                "spanId": span_id,
                "status": status,
                "tokens": tokens,
                "toolName": tool_name,
                "traceId": trace_id,
                "userId": user_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_name = d.pop("agentName")

        client_name = d.pop("clientName")

        conversation_id = d.pop("conversationId")

        def _parse_cost_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cost_usd = _parse_cost_usd(d.pop("costUsd"))

        duration_ms = d.pop("durationMs")

        input_preview = d.pop("inputPreview")

        kind = d.pop("kind")

        model = d.pop("model")

        name = d.pop("name")

        occurred_at = d.pop("occurredAt")

        output_preview = d.pop("outputPreview")

        provider = d.pop("provider")

        rejected = d.pop("rejected")

        span_id = d.pop("spanId")

        status = d.pop("status")

        tokens = d.pop("tokens")

        tool_name = d.pop("toolName")

        trace_id = d.pop("traceId")

        user_id = d.pop("userId")

        span_row_dto = cls(
            agent_name=agent_name,
            client_name=client_name,
            conversation_id=conversation_id,
            cost_usd=cost_usd,
            duration_ms=duration_ms,
            input_preview=input_preview,
            kind=kind,
            model=model,
            name=name,
            occurred_at=occurred_at,
            output_preview=output_preview,
            provider=provider,
            rejected=rejected,
            span_id=span_id,
            status=status,
            tokens=tokens,
            tool_name=tool_name,
            trace_id=trace_id,
            user_id=user_id,
        )

        return span_row_dto
