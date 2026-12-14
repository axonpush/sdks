"""OpenAI Agents SDK integration for AxonPush.

The ``openai-agents`` package exposes a :class:`RunHooks` lifecycle hook
class with five async methods: ``on_agent_start``, ``on_agent_end``,
``on_tool_start``, ``on_tool_end``, ``on_handoff``. The signatures have
been stable since 0.1.x and rely only on attribute access on
``Agent`` / ``Tool`` (``agent.name``, ``tool.name``).

Tested against ``openai-agents>=0.1.0,<2.0``.

Install::

    pip install axonpush[openai-agents]

Usage::

    from axonpush import AsyncAxonPush
    from axonpush.integrations.openai_agents import AxonPushRunHooks

    client = AsyncAxonPush(api_key="ak_...", tenant_id="org_...")
    hooks = AxonPushRunHooks(client, channel_id="ch_...")
    result = await Runner.run(agent, input="...", hooks=hooks)
"""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Dict, Literal, Optional, Union

try:
    from agents import Agent, RunContextWrapper, RunHooks, Tool
except ImportError:
    raise ImportError(
        "OpenAI Agents integration requires the 'openai-agents' extra. "
        "Install it with: pip install axonpush[openai-agents]"
    ) from None

from axonpush._evidence_context import task_metadata
from axonpush._tracing import get_or_create_trace
from axonpush.integrations import _genai
from axonpush.integrations._publisher import (
    AsyncBackgroundPublisher,
    DEFAULT_QUEUE_SIZE,
    RqPublisher,
)
from axonpush.integrations._utils import coerce_channel_id
from axonpush.models import EventType
from axonpush.integrations._task_lifecycle import TaskBoundary, declared_task

if TYPE_CHECKING:
    from axonpush.client import AsyncAxonPush

logger = logging.getLogger("axonpush")

_PublisherT = Union[AsyncBackgroundPublisher, RqPublisher, None]


class AxonPushRunHooks(RunHooks[Any]):
    """Lifecycle hooks that publish OpenAI Agents events to AxonPush."""

    def __init__(
        self,
        client: "AsyncAxonPush",
        channel_id: int | str,
        *,
        agent_id: Optional[str] = None,
        trace_id: Optional[str] = None,
        mode: Optional[Literal["background", "sync", "rq"]] = None,
        max_pending: int = DEFAULT_QUEUE_SIZE,
        rq_options: Optional[Dict[str, Any]] = None,
    ) -> None:
        self._client = client
        self._channel_id = coerce_channel_id(channel_id)
        self._default_agent_id = agent_id
        self._trace = get_or_create_trace(trace_id)

        resolved_mode = mode or "background"
        if resolved_mode == "rq":
            self._publisher: _PublisherT = RqPublisher(client, **(rq_options or {}))
        elif resolved_mode == "background":
            self._publisher = AsyncBackgroundPublisher(client, max_pending=max_pending)
        else:
            self._publisher = None

    @asynccontextmanager
    async def task(self, goal: str) -> AsyncIterator[str]:
        """Await the complete Runner call/stream here; handoffs do not end the task."""

        def emit(boundary: TaskBoundary) -> None:
            kind, payload, metadata = boundary
            self._publish(kind, EventType.CUSTOM, payload, extra_metadata=metadata)

        with declared_task(goal, emit) as task_id:
            yield task_id

    async def on_agent_start(self, context: RunContextWrapper[Any], agent: Agent[Any]) -> None:
        agent_name = getattr(agent, "name", None) or self._default_agent_id or "openai-agent"
        self._publish(
            "agent.run.start",
            EventType.AGENT_START,
            {"agent_name": agent_name, "model": _model_name(getattr(agent, "model", None))},
            agent_id=agent_name,
        )

    async def on_agent_end(
        self, context: RunContextWrapper[Any], agent: Agent[Any], output: object
    ) -> None:
        agent_name = getattr(agent, "name", None) or self._default_agent_id or "openai-agent"
        self._publish(
            "agent.run.end",
            EventType.AGENT_END,
            {
                "agent_name": agent_name,
                _genai.OUTPUT_MESSAGES: [_genai.message("assistant", _genai.plain(output))],
            },
            agent_id=agent_name,
        )

    async def on_llm_start(
        self,
        context: RunContextWrapper[Any],
        agent: Agent[Any],
        system_prompt: Optional[str],
        input_items: list[Any],
    ) -> None:
        agent_name = getattr(agent, "name", None) or self._default_agent_id or "openai-agent"
        model = getattr(agent, "model", None)
        payload: Dict[str, Any] = {
            "agent_name": agent_name,
            "gen_ai.operation.name": "chat",
            "gen_ai.provider.name": "openai",
            _genai.INPUT_MESSAGES: _genai.responses_items(input_items),
        }
        if isinstance(model, str):
            payload["gen_ai.request.model"] = model
        system = _genai.system_instructions(system_prompt)
        if system:
            payload[_genai.SYSTEM_INSTRUCTIONS] = system
        tools = _agent_tools(agent)
        if tools:
            payload[_genai.TOOL_DEFINITIONS] = tools
        self._publish("llm.start", EventType.AGENT_START, payload, agent_id=agent_name)

    async def on_llm_end(
        self, context: RunContextWrapper[Any], agent: Agent[Any], response: Any
    ) -> None:
        agent_name = getattr(agent, "name", None) or self._default_agent_id or "openai-agent"
        payload: Dict[str, Any] = {
            "agent_name": agent_name,
            _genai.OUTPUT_MESSAGES: _genai.responses_items(getattr(response, "output", None)),
            **_genai.usage_payload(getattr(response, "usage", None)),
        }
        response_id = getattr(response, "response_id", None)
        if response_id:
            payload["gen_ai.response.id"] = response_id
        self._publish("llm.end", EventType.AGENT_END, payload, agent_id=agent_name)

    async def on_tool_start(
        self, context: RunContextWrapper[Any], agent: Agent[Any], tool: Tool
    ) -> None:
        agent_name = getattr(agent, "name", None) or "openai-agent"
        tool_name = getattr(tool, "name", "unknown")
        self._publish(
            f"tool.{tool_name}.start",
            EventType.AGENT_TOOL_CALL_START,
            {
                "tool_name": tool_name,
                "agent_name": agent_name,
                _genai.TOOL_NAME: tool_name,
                **_tool_call(context),
            },
            agent_id=agent_name,
        )

    async def on_tool_end(
        self,
        context: RunContextWrapper[Any],
        agent: Agent[Any],
        tool: Tool,
        result: object,
    ) -> None:
        agent_name = getattr(agent, "name", None) or "openai-agent"
        tool_name = getattr(tool, "name", "unknown")
        self._publish(
            f"tool.{tool_name}.end",
            EventType.AGENT_TOOL_CALL_END,
            {
                "tool_name": tool_name,
                _genai.TOOL_NAME: tool_name,
                **{k: v for k, v in _tool_call(context).items() if k == _genai.TOOL_CALL_ID},
                _genai.TOOL_CALL_RESULT: _genai.parse_json(_genai.plain(result)),
            },
            agent_id=agent_name,
        )

    async def on_handoff(
        self,
        context: RunContextWrapper[Any],
        from_agent: Agent[Any],
        to_agent: Agent[Any],
    ) -> None:
        from_name = getattr(from_agent, "name", None) or "openai-agent"
        to_name = getattr(to_agent, "name", None) or "openai-agent"
        self._publish(
            "agent.handoff",
            EventType.AGENT_HANDOFF,
            {"from_agent": from_name, "to_agent": to_name},
            agent_id=from_name,
        )

    def _publish(
        self,
        identifier: str,
        event_type: EventType,
        payload: Dict[str, Any],
        *,
        agent_id: Optional[str] = None,
        extra_metadata: Optional[Dict[str, Any]] = None,
    ) -> None:
        try:
            publish_kwargs: Dict[str, Any] = {
                "identifier": identifier,
                "payload": payload,
                "channel_id": self._channel_id,
                "agent_id": agent_id or self._default_agent_id or "openai-agent",
                "agent_name": agent_id or self._default_agent_id or "openai-agent",
                "trace_id": self._trace.trace_id,
                "span_id": self._trace.next_span_id(),
                "event_type": event_type,
                "metadata": {
                    "framework": "openai-agents",
                    **task_metadata(),
                    **(extra_metadata or {}),
                },
            }

            if self._publisher is not None:
                self._publisher.submit(publish_kwargs)
                return
            logger.warning(
                "AxonPush: openai-agents handler in sync mode — event %r dropped "
                "(use mode='background' or 'rq').",
                identifier,
            )
        except Exception:
            logger.warning(
                "AxonPush: failed to emit event %r, suppressing.",
                identifier,
                exc_info=True,
            )

    async def flush(self, timeout: Optional[float] = None) -> None:
        if isinstance(self._publisher, AsyncBackgroundPublisher):
            await self._publisher.flush(timeout)
        elif self._publisher is not None:
            self._publisher.flush(timeout)

    async def close(self) -> None:
        if isinstance(self._publisher, AsyncBackgroundPublisher):
            await self._publisher.aclose()
        elif self._publisher is not None:
            self._publisher.close()
        self._publisher = None


def _tool_call(context: Any) -> Dict[str, Any]:
    payload: Dict[str, Any] = {}
    call_id = getattr(context, "tool_call_id", None)
    if call_id:
        payload[_genai.TOOL_CALL_ID] = call_id
    arguments = getattr(context, "tool_arguments", None)
    if arguments is not None:
        payload[_genai.TOOL_CALL_ARGUMENTS] = _genai.parse_json(arguments)
    return payload


def _agent_tools(agent: Any) -> Any:
    tools = []
    for tool in getattr(agent, "tools", None) or []:
        schema = getattr(tool, "params_json_schema", None)
        entry: Dict[str, Any] = {"type": "function", "name": getattr(tool, "name", None)}
        description = getattr(tool, "description", None)
        if description:
            entry["description"] = description
        if schema is not None:
            entry["parameters"] = schema
        tools.append(entry)
    return tools or None


def _model_name(model: Any) -> Optional[str]:
    if model is None or isinstance(model, str):
        return model
    for attr in ("model", "model_name", "name"):
        value = getattr(model, attr, None)
        if isinstance(value, str) and value:
            return value
    return type(model).__name__
