from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.handoff_edge_dto import HandoffEdgeDTO
    from ..models.handoff_node_dto import HandoffNodeDTO


T = TypeVar("T", bound="HandoffsOutputBody")


@_attrs_define
class HandoffsOutputBody:
    """
    Attributes:
        edges (list[HandoffEdgeDTO] | None):
        nodes (list[HandoffNodeDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    edges: list[HandoffEdgeDTO] | None
    nodes: list[HandoffNodeDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.handoff_edge_dto import HandoffEdgeDTO
        from ..models.handoff_node_dto import HandoffNodeDTO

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

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "edges": edges,
                "nodes": nodes,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.handoff_edge_dto import HandoffEdgeDTO
        from ..models.handoff_node_dto import HandoffNodeDTO

        d = dict(src_dict)

        def _parse_edges(data: object) -> list[HandoffEdgeDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                edges_type_0 = []
                _edges_type_0 = data
                for edges_type_0_item_data in _edges_type_0:
                    edges_type_0_item = HandoffEdgeDTO.from_dict(edges_type_0_item_data)

                    edges_type_0.append(edges_type_0_item)

                return edges_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HandoffEdgeDTO] | None, data)

        edges = _parse_edges(d.pop("edges"))

        def _parse_nodes(data: object) -> list[HandoffNodeDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                nodes_type_0 = []
                _nodes_type_0 = data
                for nodes_type_0_item_data in _nodes_type_0:
                    nodes_type_0_item = HandoffNodeDTO.from_dict(nodes_type_0_item_data)

                    nodes_type_0.append(nodes_type_0_item)

                return nodes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HandoffNodeDTO] | None, data)

        nodes = _parse_nodes(d.pop("nodes"))

        schema = d.pop("$schema", UNSET)

        handoffs_output_body = cls(
            edges=edges,
            nodes=nodes,
            schema=schema,
        )

        return handoffs_output_body
