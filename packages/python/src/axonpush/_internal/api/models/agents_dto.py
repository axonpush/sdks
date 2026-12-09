from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_stats_dto import AgentStatsDTO


T = TypeVar("T", bound="AgentsDTO")


@_attrs_define
class AgentsDTO:
    """
    Attributes:
        agents (list[AgentStatsDTO] | None):
        bucket_ms (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    agents: list[AgentStatsDTO] | None
    bucket_ms: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_stats_dto import AgentStatsDTO

        agents: list[dict[str, Any]] | None
        if isinstance(self.agents, list):
            agents = []
            for agents_type_0_item_data in self.agents:
                agents_type_0_item = agents_type_0_item_data.to_dict()
                agents.append(agents_type_0_item)

        else:
            agents = self.agents

        bucket_ms = self.bucket_ms

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agents": agents,
                "bucketMs": bucket_ms,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_stats_dto import AgentStatsDTO

        d = dict(src_dict)

        def _parse_agents(data: object) -> list[AgentStatsDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agents_type_0 = []
                _agents_type_0 = data
                for agents_type_0_item_data in _agents_type_0:
                    agents_type_0_item = AgentStatsDTO.from_dict(
                        agents_type_0_item_data
                    )

                    agents_type_0.append(agents_type_0_item)

                return agents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentStatsDTO] | None, data)

        agents = _parse_agents(d.pop("agents"))

        bucket_ms = d.pop("bucketMs")

        schema = d.pop("$schema", UNSET)

        agents_dto = cls(
            agents=agents,
            bucket_ms=bucket_ms,
            schema=schema,
        )

        return agents_dto
