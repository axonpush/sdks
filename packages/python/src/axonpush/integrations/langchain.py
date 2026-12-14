"""LangChain callback handlers for AxonPush.

Both a sync :class:`AxonPushCallbackHandler` (extends
:class:`langchain_core.callbacks.BaseCallbackHandler`) and an async
:class:`AsyncAxonPushCallbackHandler` (extends
:class:`langchain_core.callbacks.AsyncCallbackHandler`) are exposed.

The handlers propagate LangChain's ``run_id`` / ``parent_run_id`` through
to AxonPush as ``span_id`` / ``parent_span_id`` so a chain hierarchy in
LangChain projects cleanly into the AxonPush trace tree.

Tested against ``langchain-core>=0.1,<0.4``. The 0.2 callback API
reshape (kwargs-only ``run_id`` / ``parent_run_id`` / ``tags`` /
``metadata``) is fully supported.

Install::

    pip install axonpush[langchain]
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any, Dict, List, Literal, Optional, Union
from uuid import UUID

try:
    from langchain_core.callbacks import AsyncCallbackHandler, BaseCallbackHandler
    from langchain_core.outputs import LLMResult
except ImportError:
    raise ImportError(
        "LangChain integration requires the 'langchain' extra. "
        "Install it with: pip install axonpush[langchain]"
    ) from None

from axonpush._tracing import get_or_create_trace
from axonpush.integrations import _genai
from axonpush.integrations._exceptions import exception_payload
from axonpush.integrations._publisher import (
    AsyncBackgroundPublisher,
    BackgroundPublisher,
    DEFAULT_QUEUE_SIZE,
    DEFAULT_SHUTDOWN_TIMEOUT_S,
    RqPublisher,
)
from axonpush.integrations._utils import (
    coerce_channel_id,
    derive_model_name,
    derive_runnable_name,
    extract_run_metadata,
    safe_serialize,
)
from axonpush.models import EventType
from axonpush.integrations._task_lifecycle import DeclaredTaskGoal, FrameworkTaskLifecycle

if TYPE_CHECKING:
    from axonpush.client import AsyncAxonPush, AxonPush

logger = logging.getLogger("axonpush")

_PublisherT = Union[BackgroundPublisher, RqPublisher, None]
_AsyncPublisherT = Union[AsyncBackgroundPublisher, RqPublisher, None]


def _build_sync_publisher(
    client: "AxonPush",
    mode: str,
    queue_size: int,
    shutdown_timeout: float,
    rq_options: Optional[Dict[str, Any]],
) -> _PublisherT:
    if mode == "rq":
        return RqPublisher(client, **(rq_options or {}))
    if mode == "background":
        return BackgroundPublisher(
            client,
            queue_size=queue_size,
            shutdown_timeout=shutdown_timeout,
        )
    return None


def _build_async_publisher(
    client: "AsyncAxonPush",
    mode: str,
    max_pending: int,
    rq_options: Optional[Dict[str, Any]],
) -> _AsyncPublisherT:
    if mode == "rq":
        return RqPublisher(client, **(rq_options or {}))
    if mode == "background":
        return AsyncBackgroundPublisher(client, max_pending=max_pending)
    return None


def _publish_kwargs(
    *,
    identifier: str,
    event_type: EventType,
    payload: Dict[str, Any],
    channel_id: str,
    agent_id: str,
    trace_id: str,
    span_id: str,
    metadata: Dict[str, Any],
    run_id: Optional[UUID],
    parent_run_id: Optional[UUID],
    extra_metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    if run_id is not None:
        span_id = str(run_id)
        metadata = {**metadata, "langchain_run_id": str(run_id)}
    if extra_metadata:
        metadata = {**metadata, **extra_metadata}
    out: Dict[str, Any] = {
        "identifier": identifier,
        "payload": payload,
        "channel_id": channel_id,
        "agent_id": agent_id,
        "agent_name": agent_id,
        "trace_id": trace_id,
        "span_id": span_id,
        "event_type": event_type,
        "metadata": metadata,
    }
    if parent_run_id is not None:
        out["parent_span_id"] = str(parent_run_id)
        out["metadata"] = {
            **out["metadata"],
            "langchain_parent_run_id": str(parent_run_id),
        }
    return out


class _DeclaredTaskCallbacks:
    _tasks: FrameworkTaskLifecycle

    def _publish(
        self,
        identifier: str,
        event_type: EventType,
        payload: Dict[str, Any],
        *,
        run_id: UUID | None = None,
        parent_run_id: UUID | None = None,
        extra_metadata: Dict[str, Any] | None = None,
    ) -> None:
        raise NotImplementedError

    def _declared_start(
        self,
        run_id: UUID,
        parent_run_id: UUID | None,
        name: str,
        inputs: dict[str, Any],
        metadata: dict[str, Any] | None,
    ) -> None:
        task = self._tasks.start(
            str(run_id),
            str(parent_run_id) if parent_run_id else None,
            name=name,
            input=inputs,
            metadata=metadata,
        )
        if task:
            kind, payload, evidence = task
            self._publish(
                kind,
                EventType.CUSTOM,
                payload,
                run_id=run_id,
                parent_run_id=parent_run_id,
                extra_metadata=evidence,
            )

    def _declared_end(self, run_id: UUID, parent_run_id: UUID | None, outcome: str) -> None:
        task = self._tasks.finish(str(run_id), outcome)
        if task:
            kind, payload, evidence = task
            self._publish(
                kind,
                EventType.CUSTOM,
                payload,
                run_id=run_id,
                parent_run_id=parent_run_id,
                extra_metadata=evidence,
            )


class AxonPushCallbackHandler(_DeclaredTaskCallbacks, BaseCallbackHandler):
    """Sync LangChain callback handler that publishes to AxonPush."""

    def __init__(
        self,
        client: "AxonPush",
        channel_id: int | str,
        *,
        agent_id: str = "langchain",
        trace_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
        task_goal: DeclaredTaskGoal | None = None,
        mode: Optional[Literal["background", "sync", "rq"]] = None,
        queue_size: int = DEFAULT_QUEUE_SIZE,
        shutdown_timeout: float = DEFAULT_SHUTDOWN_TIMEOUT_S,
        rq_options: Optional[Dict[str, Any]] = None,
    ) -> None:
        self._tasks = FrameworkTaskLifecycle(task_goal, "langchain")
        self._client = client
        self._channel_id = coerce_channel_id(channel_id)
        self._agent_id = agent_id
        self._trace = get_or_create_trace(trace_id)
        self._base_metadata: Dict[str, Any] = {
            **(metadata or {}),
            "framework": "langchain",
        }
        self._publisher = _build_sync_publisher(
            client,
            mode or "background",
            queue_size,
            shutdown_timeout,
            rq_options,
        )

    def on_chain_start(
        self,
        serialized: Dict[str, Any],
        inputs: Dict[str, Any],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._declared_start(
            run_id,
            parent_run_id,
            derive_runnable_name(serialized, kwargs),
            inputs,
            kwargs.get("metadata"),
        )
        self._publish(
            "chain.start",
            EventType.AGENT_START,
            {
                "chain_type": derive_runnable_name(serialized, kwargs),
                "inputs": safe_serialize(inputs),
            },
            run_id=run_id,
            parent_run_id=parent_run_id,
            extra_metadata=extract_run_metadata(kwargs),
        )

    def on_chain_end(
        self,
        outputs: Dict[str, Any],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "chain.end",
            EventType.AGENT_END,
            {"outputs": safe_serialize(outputs)},
            run_id=run_id,
            parent_run_id=parent_run_id,
        )
        self._declared_end(run_id, parent_run_id, "succeeded")

    def on_chain_error(
        self,
        error: BaseException,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "chain.error",
            EventType.AGENT_ERROR,
            exception_payload(error),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )
        self._declared_end(run_id, parent_run_id, "failed")

    def on_llm_start(
        self,
        serialized: Dict[str, Any],
        prompts: List[str],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "llm.start",
            EventType.AGENT_START,
            {
                "model": derive_model_name(serialized, kwargs),
                **_genai.langchain_request(
                    derive_model_name(serialized, kwargs), kwargs, "text_completion"
                ),
                _genai.INPUT_MESSAGES: [_genai.message("user", prompt) for prompt in prompts],
            },
            run_id=run_id,
            parent_run_id=parent_run_id,
            extra_metadata=extract_run_metadata(kwargs),
        )

    def on_chat_model_start(
        self,
        serialized: Dict[str, Any],
        messages: List[List[Any]],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        model = derive_model_name(serialized, kwargs)
        self._publish(
            "llm.start",
            EventType.AGENT_START,
            {
                "model": model,
                **_genai.langchain_request(model, kwargs, "chat"),
                **_genai.langchain_input(messages),
            },
            run_id=run_id,
            parent_run_id=parent_run_id,
            extra_metadata=extract_run_metadata(kwargs),
        )

    def on_llm_end(
        self,
        response: LLMResult,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "llm.end",
            EventType.AGENT_END,
            _genai.langchain_output(response),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    def on_llm_new_token(
        self,
        token: str | list[str | dict[str, Any]],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "llm.token",
            EventType.AGENT_LLM_TOKEN,
            {"token": token},
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    def on_tool_start(
        self,
        serialized: Dict[str, Any],
        input_str: str,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        tool_name = (serialized or {}).get("name", "unknown")
        self._publish(
            f"tool.{tool_name}.start",
            EventType.AGENT_TOOL_CALL_START,
            _genai.langchain_tool_start(tool_name, input_str, kwargs),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    def on_tool_end(
        self,
        output: Any,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "tool.end",
            EventType.AGENT_TOOL_CALL_END,
            _genai.langchain_tool_end(output),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    def on_tool_error(
        self,
        error: BaseException,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "tool.error",
            EventType.AGENT_ERROR,
            exception_payload(error),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    def _publish(
        self,
        identifier: str,
        event_type: EventType,
        payload: Dict[str, Any],
        *,
        run_id: Optional[UUID] = None,
        parent_run_id: Optional[UUID] = None,
        extra_metadata: Optional[Dict[str, Any]] = None,
    ) -> None:
        try:
            kwargs = _publish_kwargs(
                identifier=identifier,
                event_type=event_type,
                payload=payload,
                channel_id=self._channel_id,
                agent_id=self._agent_id,
                trace_id=self._trace.trace_id,
                span_id=self._trace.next_span_id(),
                metadata={
                    **self._base_metadata,
                    **self._tasks.metadata(
                        str(run_id) if run_id else None,
                        str(parent_run_id) if parent_run_id else None,
                    ),
                },
                run_id=run_id,
                parent_run_id=parent_run_id,
                extra_metadata=extra_metadata,
            )
            if self._publisher is not None:
                self._publisher.submit(kwargs)
                return
            self._client.events.publish(**kwargs)
        except Exception:
            logger.warning(
                "AxonPush: failed to emit event %r, suppressing.",
                identifier,
                exc_info=True,
            )

    def flush(self, timeout: Optional[float] = None) -> None:
        if self._publisher is not None:
            self._publisher.flush(timeout)

    def close(self) -> None:
        if self._publisher is not None:
            self._publisher.close()
            self._publisher = None


class AsyncAxonPushCallbackHandler(_DeclaredTaskCallbacks, AsyncCallbackHandler):
    """Async LangChain callback handler that publishes to AxonPush."""

    def __init__(
        self,
        client: "AsyncAxonPush",
        channel_id: int | str,
        *,
        agent_id: str = "langchain",
        trace_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
        task_goal: DeclaredTaskGoal | None = None,
        mode: Optional[Literal["background", "sync", "rq"]] = None,
        max_pending: int = DEFAULT_QUEUE_SIZE,
        rq_options: Optional[Dict[str, Any]] = None,
    ) -> None:
        self._tasks = FrameworkTaskLifecycle(task_goal, "langchain")
        self._client = client
        self._channel_id = coerce_channel_id(channel_id)
        self._agent_id = agent_id
        self._trace = get_or_create_trace(trace_id)
        self._base_metadata: Dict[str, Any] = {
            **(metadata or {}),
            "framework": "langchain",
        }
        self._publisher = _build_async_publisher(
            client,
            mode or "background",
            max_pending,
            rq_options,
        )

    async def on_chain_start(
        self,
        serialized: Dict[str, Any],
        inputs: Dict[str, Any],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._declared_start(
            run_id,
            parent_run_id,
            derive_runnable_name(serialized, kwargs),
            inputs,
            kwargs.get("metadata"),
        )
        self._publish(
            "chain.start",
            EventType.AGENT_START,
            {
                "chain_type": derive_runnable_name(serialized, kwargs),
                "inputs": safe_serialize(inputs),
            },
            run_id=run_id,
            parent_run_id=parent_run_id,
            extra_metadata=extract_run_metadata(kwargs),
        )

    async def on_chain_end(
        self,
        outputs: Dict[str, Any],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "chain.end",
            EventType.AGENT_END,
            {"outputs": safe_serialize(outputs)},
            run_id=run_id,
            parent_run_id=parent_run_id,
        )
        self._declared_end(run_id, parent_run_id, "succeeded")

    async def on_chain_error(
        self,
        error: BaseException,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "chain.error",
            EventType.AGENT_ERROR,
            exception_payload(error),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )
        self._declared_end(run_id, parent_run_id, "failed")

    async def on_llm_start(
        self,
        serialized: Dict[str, Any],
        prompts: List[str],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "llm.start",
            EventType.AGENT_START,
            {
                "model": derive_model_name(serialized, kwargs),
                **_genai.langchain_request(
                    derive_model_name(serialized, kwargs), kwargs, "text_completion"
                ),
                _genai.INPUT_MESSAGES: [_genai.message("user", prompt) for prompt in prompts],
            },
            run_id=run_id,
            parent_run_id=parent_run_id,
            extra_metadata=extract_run_metadata(kwargs),
        )

    async def on_chat_model_start(
        self,
        serialized: Dict[str, Any],
        messages: List[List[Any]],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        model = derive_model_name(serialized, kwargs)
        self._publish(
            "llm.start",
            EventType.AGENT_START,
            {
                "model": model,
                **_genai.langchain_request(model, kwargs, "chat"),
                **_genai.langchain_input(messages),
            },
            run_id=run_id,
            parent_run_id=parent_run_id,
            extra_metadata=extract_run_metadata(kwargs),
        )

    async def on_llm_end(
        self,
        response: LLMResult,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "llm.end",
            EventType.AGENT_END,
            _genai.langchain_output(response),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    async def on_llm_new_token(
        self,
        token: str | list[str | dict[str, Any]],
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "llm.token",
            EventType.AGENT_LLM_TOKEN,
            {"token": token},
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    async def on_tool_start(
        self,
        serialized: Dict[str, Any],
        input_str: str,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        tool_name = (serialized or {}).get("name", "unknown")
        self._publish(
            f"tool.{tool_name}.start",
            EventType.AGENT_TOOL_CALL_START,
            _genai.langchain_tool_start(tool_name, input_str, kwargs),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    async def on_tool_end(
        self,
        output: Any,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "tool.end",
            EventType.AGENT_TOOL_CALL_END,
            _genai.langchain_tool_end(output),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    async def on_tool_error(
        self,
        error: BaseException,
        *,
        run_id: UUID,
        parent_run_id: Optional[UUID] = None,
        **kwargs: Any,
    ) -> None:
        self._publish(
            "tool.error",
            EventType.AGENT_ERROR,
            exception_payload(error),
            run_id=run_id,
            parent_run_id=parent_run_id,
        )

    def _publish(
        self,
        identifier: str,
        event_type: EventType,
        payload: Dict[str, Any],
        *,
        run_id: Optional[UUID] = None,
        parent_run_id: Optional[UUID] = None,
        extra_metadata: Optional[Dict[str, Any]] = None,
    ) -> None:
        try:
            kwargs = _publish_kwargs(
                identifier=identifier,
                event_type=event_type,
                payload=payload,
                channel_id=self._channel_id,
                agent_id=self._agent_id,
                trace_id=self._trace.trace_id,
                span_id=self._trace.next_span_id(),
                metadata={
                    **self._base_metadata,
                    **self._tasks.metadata(
                        str(run_id) if run_id else None,
                        str(parent_run_id) if parent_run_id else None,
                    ),
                },
                run_id=run_id,
                parent_run_id=parent_run_id,
                extra_metadata=extra_metadata,
            )
            if self._publisher is not None:
                self._publisher.submit(kwargs)
                return
            logger.warning(
                "AxonPush: async handler in sync mode — event %r dropped.",
                identifier,
            )
        except Exception:
            logger.warning(
                "AxonPush: failed to emit event %r, suppressing.",
                identifier,
                exc_info=True,
            )

    async def aflush(self, timeout: Optional[float] = None) -> None:
        if isinstance(self._publisher, AsyncBackgroundPublisher):
            await self._publisher.flush(timeout)
        elif self._publisher is not None:
            self._publisher.flush(timeout)

    async def aclose(self) -> None:
        if isinstance(self._publisher, AsyncBackgroundPublisher):
            await self._publisher.aclose()
        elif self._publisher is not None:
            self._publisher.close()
        self._publisher = None

    def flush(self, timeout: Optional[float] = None) -> None:
        if isinstance(self._publisher, RqPublisher):
            self._publisher.flush(timeout)

    def close(self) -> None:
        if isinstance(self._publisher, RqPublisher):
            self._publisher.close()
            self._publisher = None


def get_langchain_handler(
    client: "AxonPush | AsyncAxonPush",
    channel_id: int | str,
    **kwargs: Any,
) -> "AxonPushCallbackHandler | AsyncAxonPushCallbackHandler":
    """Pick the right handler class based on whether ``client`` is async."""
    from axonpush.client import AsyncAxonPush

    if isinstance(client, AsyncAxonPush):
        return AsyncAxonPushCallbackHandler(client, channel_id, **kwargs)
    return AxonPushCallbackHandler(client, channel_id, **kwargs)
