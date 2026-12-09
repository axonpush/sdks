from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.component_use import ComponentUse


T = TypeVar("T", bound="AgentReleaseProfile")


@_attrs_define
class AgentReleaseProfile:
    """
    Attributes:
        avg_tokens (float):
        failure_rate (float): 0..1
        failures (int):
        models (list[ComponentUse] | None):
        p_50_ms (float):
        p_95_ms (float):
        prompts (list[ComponentUse] | None): name@version
        providers (list[ComponentUse] | None):
        runs (int):
        tools (list[ComponentUse] | None):
        versions (list[ComponentUse] | None):
        avg_cost_usd (float | Unset): Omitted when no run carried a cost
    """

    avg_tokens: float
    failure_rate: float
    failures: int
    models: list[ComponentUse] | None
    p_50_ms: float
    p_95_ms: float
    prompts: list[ComponentUse] | None
    providers: list[ComponentUse] | None
    runs: int
    tools: list[ComponentUse] | None
    versions: list[ComponentUse] | None
    avg_cost_usd: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.component_use import ComponentUse

        avg_tokens = self.avg_tokens

        failure_rate = self.failure_rate

        failures = self.failures

        models: list[dict[str, Any]] | None
        if isinstance(self.models, list):
            models = []
            for models_type_0_item_data in self.models:
                models_type_0_item = models_type_0_item_data.to_dict()
                models.append(models_type_0_item)

        else:
            models = self.models

        p_50_ms = self.p_50_ms

        p_95_ms = self.p_95_ms

        prompts: list[dict[str, Any]] | None
        if isinstance(self.prompts, list):
            prompts = []
            for prompts_type_0_item_data in self.prompts:
                prompts_type_0_item = prompts_type_0_item_data.to_dict()
                prompts.append(prompts_type_0_item)

        else:
            prompts = self.prompts

        providers: list[dict[str, Any]] | None
        if isinstance(self.providers, list):
            providers = []
            for providers_type_0_item_data in self.providers:
                providers_type_0_item = providers_type_0_item_data.to_dict()
                providers.append(providers_type_0_item)

        else:
            providers = self.providers

        runs = self.runs

        tools: list[dict[str, Any]] | None
        if isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)

        else:
            tools = self.tools

        versions: list[dict[str, Any]] | None
        if isinstance(self.versions, list):
            versions = []
            for versions_type_0_item_data in self.versions:
                versions_type_0_item = versions_type_0_item_data.to_dict()
                versions.append(versions_type_0_item)

        else:
            versions = self.versions

        avg_cost_usd = self.avg_cost_usd

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "avgTokens": avg_tokens,
                "failureRate": failure_rate,
                "failures": failures,
                "models": models,
                "p50Ms": p_50_ms,
                "p95Ms": p_95_ms,
                "prompts": prompts,
                "providers": providers,
                "runs": runs,
                "tools": tools,
                "versions": versions,
            }
        )
        if avg_cost_usd is not UNSET:
            field_dict["avgCostUsd"] = avg_cost_usd

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.component_use import ComponentUse

        d = dict(src_dict)
        avg_tokens = d.pop("avgTokens")

        failure_rate = d.pop("failureRate")

        failures = d.pop("failures")

        def _parse_models(data: object) -> list[ComponentUse] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = []
                _models_type_0 = data
                for models_type_0_item_data in _models_type_0:
                    models_type_0_item = ComponentUse.from_dict(models_type_0_item_data)

                    models_type_0.append(models_type_0_item)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ComponentUse] | None, data)

        models = _parse_models(d.pop("models"))

        p_50_ms = d.pop("p50Ms")

        p_95_ms = d.pop("p95Ms")

        def _parse_prompts(data: object) -> list[ComponentUse] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prompts_type_0 = []
                _prompts_type_0 = data
                for prompts_type_0_item_data in _prompts_type_0:
                    prompts_type_0_item = ComponentUse.from_dict(
                        prompts_type_0_item_data
                    )

                    prompts_type_0.append(prompts_type_0_item)

                return prompts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ComponentUse] | None, data)

        prompts = _parse_prompts(d.pop("prompts"))

        def _parse_providers(data: object) -> list[ComponentUse] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                providers_type_0 = []
                _providers_type_0 = data
                for providers_type_0_item_data in _providers_type_0:
                    providers_type_0_item = ComponentUse.from_dict(
                        providers_type_0_item_data
                    )

                    providers_type_0.append(providers_type_0_item)

                return providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ComponentUse] | None, data)

        providers = _parse_providers(d.pop("providers"))

        runs = d.pop("runs")

        def _parse_tools(data: object) -> list[ComponentUse] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in _tools_type_0:
                    tools_type_0_item = ComponentUse.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ComponentUse] | None, data)

        tools = _parse_tools(d.pop("tools"))

        def _parse_versions(data: object) -> list[ComponentUse] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                versions_type_0 = []
                _versions_type_0 = data
                for versions_type_0_item_data in _versions_type_0:
                    versions_type_0_item = ComponentUse.from_dict(
                        versions_type_0_item_data
                    )

                    versions_type_0.append(versions_type_0_item)

                return versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ComponentUse] | None, data)

        versions = _parse_versions(d.pop("versions"))

        avg_cost_usd = d.pop("avgCostUsd", UNSET)

        agent_release_profile = cls(
            avg_tokens=avg_tokens,
            failure_rate=failure_rate,
            failures=failures,
            models=models,
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            prompts=prompts,
            providers=providers,
            runs=runs,
            tools=tools,
            versions=versions,
            avg_cost_usd=avg_cost_usd,
        )

        return agent_release_profile
