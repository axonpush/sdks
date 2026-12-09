from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.causality_node_status import CausalityNodeStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="CausalityNode")


@_attrs_define
class CausalityNode:
    """
    Attributes:
        hops (int): Links between this trace and the one asked about
        root (bool): The trace asked about
        started_at (str):
        status (CausalityNodeStatus):
        title (str):
        trace_id (str):
        agent_name (str | Unset):
        user_id (str | Unset):
    """

    hops: int
    root: bool
    started_at: str
    status: CausalityNodeStatus
    title: str
    trace_id: str
    agent_name: str | Unset = UNSET
    user_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        hops = self.hops

        root = self.root

        started_at = self.started_at

        status = self.status.value

        title = self.title

        trace_id = self.trace_id

        agent_name = self.agent_name

        user_id = self.user_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hops": hops,
                "root": root,
                "startedAt": started_at,
                "status": status,
                "title": title,
                "traceId": trace_id,
            }
        )
        if agent_name is not UNSET:
            field_dict["agentName"] = agent_name
        if user_id is not UNSET:
            field_dict["userId"] = user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hops = d.pop("hops")

        root = d.pop("root")

        started_at = d.pop("startedAt")

        status = CausalityNodeStatus(d.pop("status"))

        title = d.pop("title")

        trace_id = d.pop("traceId")

        agent_name = d.pop("agentName", UNSET)

        user_id = d.pop("userId", UNSET)

        causality_node = cls(
            hops=hops,
            root=root,
            started_at=started_at,
            status=status,
            title=title,
            trace_id=trace_id,
            agent_name=agent_name,
            user_id=user_id,
        )

        return causality_node
