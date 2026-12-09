from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_version_dto import AgentVersionDTO
    from ..models.named_count_dto import NamedCountDTO
    from ..models.run_stats_dto import RunStatsDTO


T = TypeVar("T", bound="AgentDTO")


@_attrs_define
class AgentDTO:
    """
    Attributes:
        agent (str):
        models (list[NamedCountDTO] | None):
        tools (list[NamedCountDTO] | None):
        totals (RunStatsDTO):
        users (int): Distinct end users in the agent's runs
        versions (list[AgentVersionDTO] | None): Most recently seen first, at most 20
        schema (str | Unset): A URL to the JSON Schema for this object.
        first_seen (str | Unset):
        last_seen (str | Unset):
    """

    agent: str
    models: list[NamedCountDTO] | None
    tools: list[NamedCountDTO] | None
    totals: RunStatsDTO
    users: int
    versions: list[AgentVersionDTO] | None
    schema: str | Unset = UNSET
    first_seen: str | Unset = UNSET
    last_seen: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_version_dto import AgentVersionDTO
        from ..models.named_count_dto import NamedCountDTO
        from ..models.run_stats_dto import RunStatsDTO

        agent = self.agent

        models: list[dict[str, Any]] | None
        if isinstance(self.models, list):
            models = []
            for models_type_0_item_data in self.models:
                models_type_0_item = models_type_0_item_data.to_dict()
                models.append(models_type_0_item)

        else:
            models = self.models

        tools: list[dict[str, Any]] | None
        if isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)

        else:
            tools = self.tools

        totals = self.totals.to_dict()

        users = self.users

        versions: list[dict[str, Any]] | None
        if isinstance(self.versions, list):
            versions = []
            for versions_type_0_item_data in self.versions:
                versions_type_0_item = versions_type_0_item_data.to_dict()
                versions.append(versions_type_0_item)

        else:
            versions = self.versions

        schema = self.schema

        first_seen = self.first_seen

        last_seen = self.last_seen

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
                "models": models,
                "tools": tools,
                "totals": totals,
                "users": users,
                "versions": versions,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_version_dto import AgentVersionDTO
        from ..models.named_count_dto import NamedCountDTO
        from ..models.run_stats_dto import RunStatsDTO

        d = dict(src_dict)
        agent = d.pop("agent")

        def _parse_models(data: object) -> list[NamedCountDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = []
                _models_type_0 = data
                for models_type_0_item_data in _models_type_0:
                    models_type_0_item = NamedCountDTO.from_dict(
                        models_type_0_item_data
                    )

                    models_type_0.append(models_type_0_item)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NamedCountDTO] | None, data)

        models = _parse_models(d.pop("models"))

        def _parse_tools(data: object) -> list[NamedCountDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in _tools_type_0:
                    tools_type_0_item = NamedCountDTO.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NamedCountDTO] | None, data)

        tools = _parse_tools(d.pop("tools"))

        totals = RunStatsDTO.from_dict(d.pop("totals"))

        users = d.pop("users")

        def _parse_versions(data: object) -> list[AgentVersionDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                versions_type_0 = []
                _versions_type_0 = data
                for versions_type_0_item_data in _versions_type_0:
                    versions_type_0_item = AgentVersionDTO.from_dict(
                        versions_type_0_item_data
                    )

                    versions_type_0.append(versions_type_0_item)

                return versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentVersionDTO] | None, data)

        versions = _parse_versions(d.pop("versions"))

        schema = d.pop("$schema", UNSET)

        first_seen = d.pop("firstSeen", UNSET)

        last_seen = d.pop("lastSeen", UNSET)

        agent_dto = cls(
            agent=agent,
            models=models,
            tools=tools,
            totals=totals,
            users=users,
            versions=versions,
            schema=schema,
            first_seen=first_seen,
            last_seen=last_seen,
        )

        return agent_dto
