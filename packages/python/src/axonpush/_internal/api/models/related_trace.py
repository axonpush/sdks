from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.related_trace_status import RelatedTraceStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="RelatedTrace")


@_attrs_define
class RelatedTrace:
    """
    Attributes:
        link_kind (str): Reported kind of the link, such as caused_by, reply_to, job_origin or inbound_client; link when
            none was reported
        started_at (str):
        status (RelatedTraceStatus):
        title (str): The related trace's root span name
        trace_id (str):
        agent_name (str | Unset):
        local_span_id (str | Unset): The span in this trace the link starts from (causedBy) or points to (ledTo)
        span_id (str | Unset): The linked span in the related trace
        user_id (str | Unset):
    """

    link_kind: str
    started_at: str
    status: RelatedTraceStatus
    title: str
    trace_id: str
    agent_name: str | Unset = UNSET
    local_span_id: str | Unset = UNSET
    span_id: str | Unset = UNSET
    user_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        link_kind = self.link_kind

        started_at = self.started_at

        status = self.status.value

        title = self.title

        trace_id = self.trace_id

        agent_name = self.agent_name

        local_span_id = self.local_span_id

        span_id = self.span_id

        user_id = self.user_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "linkKind": link_kind,
                "startedAt": started_at,
                "status": status,
                "title": title,
                "traceId": trace_id,
            }
        )
        if agent_name is not UNSET:
            field_dict["agentName"] = agent_name
        if local_span_id is not UNSET:
            field_dict["localSpanId"] = local_span_id
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if user_id is not UNSET:
            field_dict["userId"] = user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        link_kind = d.pop("linkKind")

        started_at = d.pop("startedAt")

        status = RelatedTraceStatus(d.pop("status"))

        title = d.pop("title")

        trace_id = d.pop("traceId")

        agent_name = d.pop("agentName", UNSET)

        local_span_id = d.pop("localSpanId", UNSET)

        span_id = d.pop("spanId", UNSET)

        user_id = d.pop("userId", UNSET)

        related_trace = cls(
            link_kind=link_kind,
            started_at=started_at,
            status=status,
            title=title,
            trace_id=trace_id,
            agent_name=agent_name,
            local_span_id=local_span_id,
            span_id=span_id,
            user_id=user_id,
        )

        return related_trace
