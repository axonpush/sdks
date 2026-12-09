from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_release_diff import AgentReleaseDiff


T = TypeVar("T", bound="ReleaseAgentsOutputBody")


@_attrs_define
class ReleaseAgentsOutputBody:
    """
    Attributes:
        agents (list[AgentReleaseDiff] | None):
        release (str):
        releases (list[str] | None): Releases with agent work in the window, newest first, for choosing a baseline
        schema (str | Unset): A URL to the JSON Schema for this object.
        baseline (str | Unset): Empty when there is no earlier release to compare with
    """

    agents: list[AgentReleaseDiff] | None
    release: str
    releases: list[str] | None
    schema: str | Unset = UNSET
    baseline: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_release_diff import AgentReleaseDiff

        agents: list[dict[str, Any]] | None
        if isinstance(self.agents, list):
            agents = []
            for agents_type_0_item_data in self.agents:
                agents_type_0_item = agents_type_0_item_data.to_dict()
                agents.append(agents_type_0_item)

        else:
            agents = self.agents

        release = self.release

        releases: list[str] | None
        if isinstance(self.releases, list):
            releases = self.releases

        else:
            releases = self.releases

        schema = self.schema

        baseline = self.baseline

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agents": agents,
                "release": release,
                "releases": releases,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if baseline is not UNSET:
            field_dict["baseline"] = baseline

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_release_diff import AgentReleaseDiff

        d = dict(src_dict)

        def _parse_agents(data: object) -> list[AgentReleaseDiff] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agents_type_0 = []
                _agents_type_0 = data
                for agents_type_0_item_data in _agents_type_0:
                    agents_type_0_item = AgentReleaseDiff.from_dict(
                        agents_type_0_item_data
                    )

                    agents_type_0.append(agents_type_0_item)

                return agents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentReleaseDiff] | None, data)

        agents = _parse_agents(d.pop("agents"))

        release = d.pop("release")

        def _parse_releases(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                releases_type_0 = cast(list[str], data)

                return releases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        releases = _parse_releases(d.pop("releases"))

        schema = d.pop("$schema", UNSET)

        baseline = d.pop("baseline", UNSET)

        release_agents_output_body = cls(
            agents=agents,
            release=release,
            releases=releases,
            schema=schema,
            baseline=baseline,
        )

        return release_agents_output_body
