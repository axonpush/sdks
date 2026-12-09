from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_edge import AgentEdge
    from ..models.causality_edge import CausalityEdge
    from ..models.causality_node import CausalityNode


T = TypeVar("T", bound="CausalityOutputBody")


@_attrs_define
class CausalityOutputBody:
    """
    Attributes:
        agent_edges (list[AgentEdge] | None): Which agent's work caused which agent's, with counts
        edges (list[CausalityEdge] | None):
        nodes (list[CausalityNode] | None): Traces in start order
        trace_id (str):
        truncated (bool): true when the chain has more than 60 traces
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    agent_edges: list[AgentEdge] | None
    edges: list[CausalityEdge] | None
    nodes: list[CausalityNode] | None
    trace_id: str
    truncated: bool
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_edge import AgentEdge
        from ..models.causality_edge import CausalityEdge
        from ..models.causality_node import CausalityNode

        agent_edges: list[dict[str, Any]] | None
        if isinstance(self.agent_edges, list):
            agent_edges = []
            for agent_edges_type_0_item_data in self.agent_edges:
                agent_edges_type_0_item = agent_edges_type_0_item_data.to_dict()
                agent_edges.append(agent_edges_type_0_item)

        else:
            agent_edges = self.agent_edges

        edges: list[dict[str, Any]] | None
        if isinstance(self.edges, list):
            edges = []
            for edges_type_0_item_data in self.edges:
                edges_type_0_item = edges_type_0_item_data.to_dict()
                edges.append(edges_type_0_item)

        else:
            edges = self.edges

        nodes: list[dict[str, Any]] | None
        if isinstance(self.nodes, list):
            nodes = []
            for nodes_type_0_item_data in self.nodes:
                nodes_type_0_item = nodes_type_0_item_data.to_dict()
                nodes.append(nodes_type_0_item)

        else:
            nodes = self.nodes

        trace_id = self.trace_id

        truncated = self.truncated

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agentEdges": agent_edges,
                "edges": edges,
                "nodes": nodes,
                "traceId": trace_id,
                "truncated": truncated,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_edge import AgentEdge
        from ..models.causality_edge import CausalityEdge
        from ..models.causality_node import CausalityNode

        d = dict(src_dict)

        def _parse_agent_edges(data: object) -> list[AgentEdge] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agent_edges_type_0 = []
                _agent_edges_type_0 = data
                for agent_edges_type_0_item_data in _agent_edges_type_0:
                    agent_edges_type_0_item = AgentEdge.from_dict(
                        agent_edges_type_0_item_data
                    )

                    agent_edges_type_0.append(agent_edges_type_0_item)

                return agent_edges_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentEdge] | None, data)

        agent_edges = _parse_agent_edges(d.pop("agentEdges"))

        def _parse_edges(data: object) -> list[CausalityEdge] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                edges_type_0 = []
                _edges_type_0 = data
                for edges_type_0_item_data in _edges_type_0:
                    edges_type_0_item = CausalityEdge.from_dict(edges_type_0_item_data)

                    edges_type_0.append(edges_type_0_item)

                return edges_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CausalityEdge] | None, data)

        edges = _parse_edges(d.pop("edges"))

        def _parse_nodes(data: object) -> list[CausalityNode] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                nodes_type_0 = []
                _nodes_type_0 = data
                for nodes_type_0_item_data in _nodes_type_0:
                    nodes_type_0_item = CausalityNode.from_dict(nodes_type_0_item_data)

                    nodes_type_0.append(nodes_type_0_item)

                return nodes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CausalityNode] | None, data)

        nodes = _parse_nodes(d.pop("nodes"))

        trace_id = d.pop("traceId")

        truncated = d.pop("truncated")

        schema = d.pop("$schema", UNSET)

        causality_output_body = cls(
            agent_edges=agent_edges,
            edges=edges,
            nodes=nodes,
            trace_id=trace_id,
            truncated=truncated,
            schema=schema,
        )

        return causality_output_body
