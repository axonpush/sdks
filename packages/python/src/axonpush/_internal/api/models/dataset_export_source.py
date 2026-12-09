from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_source_kind import DatasetExportSourceKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportSource")


@_attrs_define
class DatasetExportSource:
    """
    Attributes:
        kind (DatasetExportSourceKind):
        agents (list[str] | None | Unset):
        apps (list[str] | None | Unset):
        clients (list[str] | None | Unset):
        dataset_id (str | Unset):
        dataset_version (int | Unset): 0 reads the latest version at run time
        environments (list[str] | None | Unset):
        models (list[str] | None | Unset):
        outcomes (list[str] | None | Unset): ok, failed or refused
        queue_id (str | Unset):
        since (str | Unset): RFC 3339; activity from this time
        tools (list[str] | None | Unset):
        trace_ids (list[str] | None | Unset): Exactly these traces, from a selection
        until (str | Unset): RFC 3339; activity before this time
    """

    kind: DatasetExportSourceKind
    agents: list[str] | None | Unset = UNSET
    apps: list[str] | None | Unset = UNSET
    clients: list[str] | None | Unset = UNSET
    dataset_id: str | Unset = UNSET
    dataset_version: int | Unset = UNSET
    environments: list[str] | None | Unset = UNSET
    models: list[str] | None | Unset = UNSET
    outcomes: list[str] | None | Unset = UNSET
    queue_id: str | Unset = UNSET
    since: str | Unset = UNSET
    tools: list[str] | None | Unset = UNSET
    trace_ids: list[str] | None | Unset = UNSET
    until: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        agents: list[str] | None | Unset
        if isinstance(self.agents, Unset):
            agents = UNSET
        elif isinstance(self.agents, list):
            agents = self.agents

        else:
            agents = self.agents

        apps: list[str] | None | Unset
        if isinstance(self.apps, Unset):
            apps = UNSET
        elif isinstance(self.apps, list):
            apps = self.apps

        else:
            apps = self.apps

        clients: list[str] | None | Unset
        if isinstance(self.clients, Unset):
            clients = UNSET
        elif isinstance(self.clients, list):
            clients = self.clients

        else:
            clients = self.clients

        dataset_id = self.dataset_id

        dataset_version = self.dataset_version

        environments: list[str] | None | Unset
        if isinstance(self.environments, Unset):
            environments = UNSET
        elif isinstance(self.environments, list):
            environments = self.environments

        else:
            environments = self.environments

        models: list[str] | None | Unset
        if isinstance(self.models, Unset):
            models = UNSET
        elif isinstance(self.models, list):
            models = self.models

        else:
            models = self.models

        outcomes: list[str] | None | Unset
        if isinstance(self.outcomes, Unset):
            outcomes = UNSET
        elif isinstance(self.outcomes, list):
            outcomes = self.outcomes

        else:
            outcomes = self.outcomes

        queue_id = self.queue_id

        since = self.since

        tools: list[str] | None | Unset
        if isinstance(self.tools, Unset):
            tools = UNSET
        elif isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        trace_ids: list[str] | None | Unset
        if isinstance(self.trace_ids, Unset):
            trace_ids = UNSET
        elif isinstance(self.trace_ids, list):
            trace_ids = self.trace_ids

        else:
            trace_ids = self.trace_ids

        until = self.until

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if agents is not UNSET:
            field_dict["agents"] = agents
        if apps is not UNSET:
            field_dict["apps"] = apps
        if clients is not UNSET:
            field_dict["clients"] = clients
        if dataset_id is not UNSET:
            field_dict["datasetId"] = dataset_id
        if dataset_version is not UNSET:
            field_dict["datasetVersion"] = dataset_version
        if environments is not UNSET:
            field_dict["environments"] = environments
        if models is not UNSET:
            field_dict["models"] = models
        if outcomes is not UNSET:
            field_dict["outcomes"] = outcomes
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if since is not UNSET:
            field_dict["since"] = since
        if tools is not UNSET:
            field_dict["tools"] = tools
        if trace_ids is not UNSET:
            field_dict["traceIds"] = trace_ids
        if until is not UNSET:
            field_dict["until"] = until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = DatasetExportSourceKind(d.pop("kind"))

        def _parse_agents(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agents_type_0 = cast(list[str], data)

                return agents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        agents = _parse_agents(d.pop("agents", UNSET))

        def _parse_apps(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                apps_type_0 = cast(list[str], data)

                return apps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        apps = _parse_apps(d.pop("apps", UNSET))

        def _parse_clients(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                clients_type_0 = cast(list[str], data)

                return clients_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        clients = _parse_clients(d.pop("clients", UNSET))

        dataset_id = d.pop("datasetId", UNSET)

        dataset_version = d.pop("datasetVersion", UNSET)

        def _parse_environments(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                environments_type_0 = cast(list[str], data)

                return environments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        environments = _parse_environments(d.pop("environments", UNSET))

        def _parse_models(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = cast(list[str], data)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        models = _parse_models(d.pop("models", UNSET))

        def _parse_outcomes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                outcomes_type_0 = cast(list[str], data)

                return outcomes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        outcomes = _parse_outcomes(d.pop("outcomes", UNSET))

        queue_id = d.pop("queueId", UNSET)

        since = d.pop("since", UNSET)

        def _parse_tools(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = cast(list[str], data)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tools = _parse_tools(d.pop("tools", UNSET))

        def _parse_trace_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                trace_ids_type_0 = cast(list[str], data)

                return trace_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        trace_ids = _parse_trace_ids(d.pop("traceIds", UNSET))

        until = d.pop("until", UNSET)

        dataset_export_source = cls(
            kind=kind,
            agents=agents,
            apps=apps,
            clients=clients,
            dataset_id=dataset_id,
            dataset_version=dataset_version,
            environments=environments,
            models=models,
            outcomes=outcomes,
            queue_id=queue_id,
            since=since,
            tools=tools,
            trace_ids=trace_ids,
            until=until,
        )

        return dataset_export_source
