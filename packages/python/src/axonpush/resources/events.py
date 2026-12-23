"""Events resource — publish (``POST /event``) and search (``GET /events``)."""

from __future__ import annotations

import json
from uuid import uuid4

from collections.abc import Callable, Mapping
from datetime import datetime
from typing import TYPE_CHECKING, Any

from axonpush._internal.api.api.event import create_event as _create_op
from axonpush._internal.api.api.events import events_search as _search_op
from axonpush._internal.api.models import (
    EventBody,
    EventBodyMetadata,
    EventBodyPayload,
)
from axonpush._internal.api.types import UNSET
from axonpush._internal.transport import environment_header
from axonpush._tracing import active_otel_span_ids, current_trace, get_or_create_trace
from axonpush.request_context import capture_event
from axonpush.models import Event, EventType

if TYPE_CHECKING:
    from axonpush.resources._base import AsyncClientProtocol, SyncClientProtocol


def _coerce_event_type(value: EventType | str | None) -> str | object:
    if value is None:
        return UNSET
    if isinstance(value, EventType):
        return value.value
    return value


def _filter_kwargs(values: dict[str, Any]) -> dict[str, Any]:
    """Drop keys whose value is ``None`` so the generated op sees ``UNSET``."""
    return {k: v for k, v in values.items() if v is not None}


def _build_event_body(
    *,
    identifier: str,
    payload: dict[str, Any],
    channel_id: str,
    agent_id: str | None,
    trace_id: str | None,
    span_id: str | None,
    agent_name: str | None = None,
    parent_span_id: str | None,
    dedup_key: str | None,
    event_type: EventType | str | None,
    metadata: dict[str, Any] | None,
    prompt_id: str | None,
    prompt_version_id: str | None,
    redact: Callable[[Any], Any] | None = None,
    occurred_at: datetime | None = None,
    expires_at: datetime | None = None,
) -> EventBody:
    """Assemble the generated :class:`EventBody` with ``UNSET`` for omitted optionals."""
    otel = active_otel_span_ids() if trace_id is None and current_trace() is None else None
    if parent_span_id is None and otel is not None:
        parent_span_id = otel[1]
    trace = get_or_create_trace(trace_id)
    resolved_trace = trace.trace_id
    resolved_span = span_id if span_id is not None else trace.next_span_id()

    payload_dto = EventBodyPayload()
    payload_dto.additional_properties = dict(redact(payload) if redact is not None else payload)

    metadata_dto: EventBodyMetadata | object = UNSET
    canonical_metadata = dict(metadata or {})
    if agent_name is not None:
        canonical_metadata["gen_ai.agent.name"] = agent_name
    if prompt_id is not None:
        canonical_metadata["gen_ai.prompt.id"] = prompt_id
    if prompt_version_id is not None:
        canonical_metadata["gen_ai.prompt.version"] = prompt_version_id
    if canonical_metadata:
        md = EventBodyMetadata()
        md.additional_properties = dict(
            redact(canonical_metadata) if redact is not None else canonical_metadata
        )
        metadata_dto = md

    return EventBody(
        channel_id=channel_id,
        identifier=identifier,
        payload=payload_dto,
        agent_id=agent_id if agent_id is not None else UNSET,
        trace_id=resolved_trace,
        span_id=resolved_span,
        parent_span_id=parent_span_id if parent_span_id is not None else UNSET,
        dedup_key=dedup_key or str(uuid4()),
        occurred_at=occurred_at if occurred_at is not None else UNSET,
        expires_at=expires_at if expires_at is not None else UNSET,
        event_type=_coerce_event_type(event_type),  # type: ignore[arg-type]
        metadata=metadata_dto,  # type: ignore[arg-type]
    )


_OPTIONAL_BODY_FIELDS = (
    "agent_id",
    "trace_id",
    "span_id",
    "parent_span_id",
    "dedup_key",
    "event_type",
    "metadata",
    "prompt_id",
    "prompt_version_id",
)


def encode_event(client: object, params: Mapping[str, Any]) -> tuple[bytes, str | None]:
    """Encode ``publish`` arguments once for delivery: the JSON body and its environment."""
    fields = {**dict.fromkeys(_OPTIONAL_BODY_FIELDS), **params}
    environment = fields.pop("environment", None)
    body = _build_event_body(redact=_client_redactor(client), **fields)
    text = json.dumps(body.to_dict(), ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return text.encode("utf-8", "replace"), environment


def _client_redactor(client: object) -> Callable[[Any], Any] | None:
    redactor = getattr(client, "_redact_telemetry", None)
    return redactor if callable(redactor) else None


class Events:
    """Publish and search events."""

    def __init__(self, client: SyncClientProtocol) -> None:
        self._client = client

    def publish(
        self,
        identifier: str,
        payload: dict[str, Any],
        channel_id: str,
        *,
        agent_id: str | None = None,
        agent_name: str | None = None,
        trace_id: str | None = None,
        span_id: str | None = None,
        parent_span_id: str | None = None,
        dedup_key: str | None = None,
        event_type: EventType | str | None = None,
        metadata: dict[str, Any] | None = None,
        prompt_id: str | None = None,
        prompt_version_id: str | None = None,
        occurred_at: datetime | None = None,
        expires_at: datetime | None = None,
        environment: str | None = None,
    ) -> Event | None:
        """Publish a single event to a channel via ``POST /event``.

        Args:
            identifier: Event identifier / operation name.
            payload: Event body.
            channel_id: Target channel id.
            agent_id: Optional id of the agent that emitted the event.
            agent_name: Optional agent name, sent as ``gen_ai.agent.name`` so the
                event is grouped under that agent.
            trace_id: Optional trace id; one is auto-created when omitted.
            span_id: Optional span id for span linking.
            parent_span_id: Optional parent span id.
            dedup_key: Optional idempotency key for the ingest pipeline.
            event_type: Enum or string. Defaults to ``custom`` server-side.
            metadata: Free-form metadata map.
            prompt_id: Optional prompt registry identifier (folded into metadata).
            prompt_version_id: Optional prompt version (folded into metadata).
            environment: Optional environment for this event, sent as the
                ``X-Axonpush-Environment`` header. Overrides the client default.

        Returns:
            The :class:`Event` ingest ack (``event_id`` + ``status``), or
            ``None`` when the write failed and ``fail_open`` is on.

        Raises:
            AxonPushError: When the write fails and ``fail_open`` is False.
            ValueError: When the event contradicts the bound request context.
        """
        context_params = capture_event(
            self._client, {"metadata": metadata, "environment": environment, "payload": payload}
        )
        metadata = context_params.get("metadata")
        environment = context_params.get("environment")
        body = _build_event_body(
            identifier=identifier,
            payload=payload,
            channel_id=channel_id,
            agent_id=agent_id,
            agent_name=agent_name,
            trace_id=trace_id,
            span_id=span_id,
            parent_span_id=parent_span_id,
            dedup_key=dedup_key,
            event_type=event_type,
            metadata=metadata,
            prompt_id=prompt_id,
            prompt_version_id=prompt_version_id,
            redact=_client_redactor(self._client),
            occurred_at=occurred_at,
            expires_at=expires_at,
        )
        with environment_header(environment):
            return self._client._invoke(_create_op, body=body)

    def search(
        self,
        *,
        since: str | None = None,
        until: str | None = None,
        limit: int | None = None,
        app_id: str | None = None,
        channel_id: str | None = None,
        environment_id: str | None = None,
        event_type: str | None = None,
        source: str | None = None,
        status: str | None = None,
        trace_id: str | None = None,
        agent_id: str | None = None,
        agent_name: str | None = None,
        tool_name: str | None = None,
        semantic_kind: str | None = None,
        service_name: str | None = None,
        operation_name: str | None = None,
        error_type: str | None = None,
        q: str | None = None,
        attr_key: str | None = None,
        attr_value: str | None = None,
    ) -> Any | None:
        """Search events across the organization via ``GET /events``.

        All filters are AND-ed; omit a filter to include everything.

        Args:
            since: ISO 8601 datetime, inclusive lower bound.
            until: ISO 8601 datetime, exclusive upper bound.
            limit: Page size.
            app_id: Restrict to a single app id.
            channel_id: Restrict to a single channel id.
            environment_id: Restrict to a single environment id.
            event_type: Filter by canonical event type.
            source: Filter by ingest source (``app``, ``sentry``, ``otlp``).
            status: Filter by event status.
            trace_id: Filter by trace id.
            agent_id: Filter by agent id (tool-call / handoff spans carry one).
            agent_name: Filter by agent name.
            tool_name: Filter by tool name (``gen_ai.tool.name``).
            semantic_kind: Filter by semantic kind (``agent``, ``tool``,
                ``llm``, ``retriever``, ``db``, ``http``, ``log``).
            service_name: Filter by ``service.name``.
            operation_name: Filter by operation name.
            error_type: Filter by error type.
            q: Case-insensitive free-text match over event fields.
            attr_key: Attribute key to match.
            attr_value: Attribute value to match.

        Returns:
            A :class:`SearchEventsOutputBody` (``events`` list).
        """
        kwargs = _filter_kwargs(
            {
                "since": since,
                "until": until,
                "limit": limit,
                "app_id": app_id,
                "channel_id": channel_id,
                "environment_id": environment_id,
                "event_type": event_type,
                "source": source,
                "status": status,
                "trace_id": trace_id,
                "agent_id": agent_id,
                "agent_name": agent_name,
                "tool_name": tool_name,
                "semantic_kind": semantic_kind,
                "service_name": service_name,
                "operation_name": operation_name,
                "error_type": error_type,
                "q": q,
                "attr_key": attr_key,
                "attr_value": attr_value,
            }
        )
        return self._client._invoke(_search_op, **kwargs)


class AsyncEvents:
    """Async sibling of :class:`Events`."""

    def __init__(self, client: AsyncClientProtocol) -> None:
        self._client = client

    async def publish(
        self,
        identifier: str,
        payload: dict[str, Any],
        channel_id: str,
        *,
        agent_id: str | None = None,
        agent_name: str | None = None,
        trace_id: str | None = None,
        span_id: str | None = None,
        parent_span_id: str | None = None,
        dedup_key: str | None = None,
        event_type: EventType | str | None = None,
        metadata: dict[str, Any] | None = None,
        prompt_id: str | None = None,
        prompt_version_id: str | None = None,
        occurred_at: datetime | None = None,
        expires_at: datetime | None = None,
        environment: str | None = None,
    ) -> Event | None:
        """Publish a single event to a channel. See :meth:`Events.publish`."""
        context_params = capture_event(
            self._client, {"metadata": metadata, "environment": environment, "payload": payload}
        )
        metadata = context_params.get("metadata")
        environment = context_params.get("environment")
        body = _build_event_body(
            identifier=identifier,
            payload=payload,
            channel_id=channel_id,
            agent_id=agent_id,
            agent_name=agent_name,
            trace_id=trace_id,
            span_id=span_id,
            parent_span_id=parent_span_id,
            dedup_key=dedup_key,
            event_type=event_type,
            metadata=metadata,
            prompt_id=prompt_id,
            prompt_version_id=prompt_version_id,
            redact=_client_redactor(self._client),
            occurred_at=occurred_at,
            expires_at=expires_at,
        )
        with environment_header(environment):
            return await self._client._invoke(_create_op, body=body)

    async def search(
        self,
        *,
        since: str | None = None,
        until: str | None = None,
        limit: int | None = None,
        app_id: str | None = None,
        channel_id: str | None = None,
        environment_id: str | None = None,
        event_type: str | None = None,
        source: str | None = None,
        status: str | None = None,
        trace_id: str | None = None,
        agent_id: str | None = None,
        agent_name: str | None = None,
        tool_name: str | None = None,
        semantic_kind: str | None = None,
        service_name: str | None = None,
        operation_name: str | None = None,
        error_type: str | None = None,
        q: str | None = None,
        attr_key: str | None = None,
        attr_value: str | None = None,
    ) -> Any | None:
        """Search events. See :meth:`Events.search`."""
        kwargs = _filter_kwargs(
            {
                "since": since,
                "until": until,
                "limit": limit,
                "app_id": app_id,
                "channel_id": channel_id,
                "environment_id": environment_id,
                "event_type": event_type,
                "source": source,
                "status": status,
                "trace_id": trace_id,
                "agent_id": agent_id,
                "agent_name": agent_name,
                "tool_name": tool_name,
                "semantic_kind": semantic_kind,
                "service_name": service_name,
                "operation_name": operation_name,
                "error_type": error_type,
                "q": q,
                "attr_key": attr_key,
                "attr_value": attr_value,
            }
        )
        return await self._client._invoke(_search_op, **kwargs)
