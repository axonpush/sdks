from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.trace_summary_dto_category import TraceSummaryDTOCategory
from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceSummaryDTO")


@_attrs_define
class TraceSummaryDTO:
    """
    Attributes:
        activity_class (str):
        agents (list[str] | None): Every agent with a span in the trace, by name else id
        category (TraceSummaryDTOCategory): agent when any span is agent work (GenAI, model, agent or MCP tool, or
            axonpush.trace.category=agent); otherwise application
        client_name (str):
        client_version (str):
        conversation_id (str):
        cost_usd (float | None): Null when no span reported or priced a cost
        customer (str): The customer the run served: the root span's customer attribute, else its company (companyId);
            never the end user, which is userId
        duration_ms (float):
        ended_at (str):
        environment (str):
        error_count (int):
        event_count (int): Every stored event in the trace: spans, logs and the rest
        first_error_type (str):
        input_preview (str): Up to 200 characters of the root tool arguments or the first model input; empty without
            content access
        log_count (int): Log records (including captured errors) attached to the trace
        model_call_count (int):
        models (list[str] | None):
        outcome (str):
        output_preview (str): Up to 200 characters of the root tool result or the last model output; empty without
            content access
        providers (list[str] | None):
        rejected_count (int): Agent refusals: a rejected outcome on work that is not an HTTP request, or a model refusal
            or content filter stop
        release (str):
        root_kind (str): Semantic kind of the root span
        root_span_name (str):
        service_name (str):
        session_id (str):
        source (str): Ingest source of the root span: sdk, otlp, sentry, ...
        span_count (int): Spans (steps) in the trace; log records, error events and feedback are not counted
        started_at (str):
        title (str): Human title: the tool, agent, model call or MCP method the trace is about; never an id or transport
            route
        tool_call_count (int): Tool calls in the trace: one per tool span, however many events it reported
        tools (list[str] | None): Distinct tool names in first-call order, at most 8
        total_tokens (int):
        trace_id (str):
        workflow (str):
        agent_id (str | Unset):
        agent_name (str | Unset):
        company_id (str | Unset): Company of the root span, else of any span: organization.id, company.id or the company
            subject in telemetry.subjects
        user_id (str | Unset): End user of the root span
    """

    activity_class: str
    agents: list[str] | None
    category: TraceSummaryDTOCategory
    client_name: str
    client_version: str
    conversation_id: str
    cost_usd: float | None
    customer: str
    duration_ms: float
    ended_at: str
    environment: str
    error_count: int
    event_count: int
    first_error_type: str
    input_preview: str
    log_count: int
    model_call_count: int
    models: list[str] | None
    outcome: str
    output_preview: str
    providers: list[str] | None
    rejected_count: int
    release: str
    root_kind: str
    root_span_name: str
    service_name: str
    session_id: str
    source: str
    span_count: int
    started_at: str
    title: str
    tool_call_count: int
    tools: list[str] | None
    total_tokens: int
    trace_id: str
    workflow: str
    agent_id: str | Unset = UNSET
    agent_name: str | Unset = UNSET
    company_id: str | Unset = UNSET
    user_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        activity_class = self.activity_class

        agents: list[str] | None
        if isinstance(self.agents, list):
            agents = self.agents

        else:
            agents = self.agents

        category = self.category.value

        client_name = self.client_name

        client_version = self.client_version

        conversation_id = self.conversation_id

        cost_usd: float | None
        cost_usd = self.cost_usd

        customer = self.customer

        duration_ms = self.duration_ms

        ended_at = self.ended_at

        environment = self.environment

        error_count = self.error_count

        event_count = self.event_count

        first_error_type = self.first_error_type

        input_preview = self.input_preview

        log_count = self.log_count

        model_call_count = self.model_call_count

        models: list[str] | None
        if isinstance(self.models, list):
            models = self.models

        else:
            models = self.models

        outcome = self.outcome

        output_preview = self.output_preview

        providers: list[str] | None
        if isinstance(self.providers, list):
            providers = self.providers

        else:
            providers = self.providers

        rejected_count = self.rejected_count

        release = self.release

        root_kind = self.root_kind

        root_span_name = self.root_span_name

        service_name = self.service_name

        session_id = self.session_id

        source = self.source

        span_count = self.span_count

        started_at = self.started_at

        title = self.title

        tool_call_count = self.tool_call_count

        tools: list[str] | None
        if isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        total_tokens = self.total_tokens

        trace_id = self.trace_id

        workflow = self.workflow

        agent_id = self.agent_id

        agent_name = self.agent_name

        company_id = self.company_id

        user_id = self.user_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "activityClass": activity_class,
                "agents": agents,
                "category": category,
                "clientName": client_name,
                "clientVersion": client_version,
                "conversationId": conversation_id,
                "costUsd": cost_usd,
                "customer": customer,
                "durationMs": duration_ms,
                "endedAt": ended_at,
                "environment": environment,
                "errorCount": error_count,
                "eventCount": event_count,
                "firstErrorType": first_error_type,
                "inputPreview": input_preview,
                "logCount": log_count,
                "modelCallCount": model_call_count,
                "models": models,
                "outcome": outcome,
                "outputPreview": output_preview,
                "providers": providers,
                "rejectedCount": rejected_count,
                "release": release,
                "rootKind": root_kind,
                "rootSpanName": root_span_name,
                "serviceName": service_name,
                "sessionId": session_id,
                "source": source,
                "spanCount": span_count,
                "startedAt": started_at,
                "title": title,
                "toolCallCount": tool_call_count,
                "tools": tools,
                "totalTokens": total_tokens,
                "traceId": trace_id,
                "workflow": workflow,
            }
        )
        if agent_id is not UNSET:
            field_dict["agentId"] = agent_id
        if agent_name is not UNSET:
            field_dict["agentName"] = agent_name
        if company_id is not UNSET:
            field_dict["companyId"] = company_id
        if user_id is not UNSET:
            field_dict["userId"] = user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        activity_class = d.pop("activityClass")

        def _parse_agents(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agents_type_0 = cast(list[str], data)

                return agents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        agents = _parse_agents(d.pop("agents"))

        category = TraceSummaryDTOCategory(d.pop("category"))

        client_name = d.pop("clientName")

        client_version = d.pop("clientVersion")

        conversation_id = d.pop("conversationId")

        def _parse_cost_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cost_usd = _parse_cost_usd(d.pop("costUsd"))

        customer = d.pop("customer")

        duration_ms = d.pop("durationMs")

        ended_at = d.pop("endedAt")

        environment = d.pop("environment")

        error_count = d.pop("errorCount")

        event_count = d.pop("eventCount")

        first_error_type = d.pop("firstErrorType")

        input_preview = d.pop("inputPreview")

        log_count = d.pop("logCount")

        model_call_count = d.pop("modelCallCount")

        def _parse_models(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = cast(list[str], data)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        models = _parse_models(d.pop("models"))

        outcome = d.pop("outcome")

        output_preview = d.pop("outputPreview")

        def _parse_providers(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                providers_type_0 = cast(list[str], data)

                return providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        providers = _parse_providers(d.pop("providers"))

        rejected_count = d.pop("rejectedCount")

        release = d.pop("release")

        root_kind = d.pop("rootKind")

        root_span_name = d.pop("rootSpanName")

        service_name = d.pop("serviceName")

        session_id = d.pop("sessionId")

        source = d.pop("source")

        span_count = d.pop("spanCount")

        started_at = d.pop("startedAt")

        title = d.pop("title")

        tool_call_count = d.pop("toolCallCount")

        def _parse_tools(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = cast(list[str], data)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        tools = _parse_tools(d.pop("tools"))

        total_tokens = d.pop("totalTokens")

        trace_id = d.pop("traceId")

        workflow = d.pop("workflow")

        agent_id = d.pop("agentId", UNSET)

        agent_name = d.pop("agentName", UNSET)

        company_id = d.pop("companyId", UNSET)

        user_id = d.pop("userId", UNSET)

        trace_summary_dto = cls(
            activity_class=activity_class,
            agents=agents,
            category=category,
            client_name=client_name,
            client_version=client_version,
            conversation_id=conversation_id,
            cost_usd=cost_usd,
            customer=customer,
            duration_ms=duration_ms,
            ended_at=ended_at,
            environment=environment,
            error_count=error_count,
            event_count=event_count,
            first_error_type=first_error_type,
            input_preview=input_preview,
            log_count=log_count,
            model_call_count=model_call_count,
            models=models,
            outcome=outcome,
            output_preview=output_preview,
            providers=providers,
            rejected_count=rejected_count,
            release=release,
            root_kind=root_kind,
            root_span_name=root_span_name,
            service_name=service_name,
            session_id=session_id,
            source=source,
            span_count=span_count,
            started_at=started_at,
            title=title,
            tool_call_count=tool_call_count,
            tools=tools,
            total_tokens=total_tokens,
            trace_id=trace_id,
            workflow=workflow,
            agent_id=agent_id,
            agent_name=agent_name,
            company_id=company_id,
            user_id=user_id,
        )

        return trace_summary_dto
