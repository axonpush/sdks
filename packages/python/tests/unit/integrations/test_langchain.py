"""Unit tests for the LangChain callback handlers."""

from __future__ import annotations

import uuid

import pytest

pytest.importorskip("langchain_core")

from axonpush.integrations.langchain import (  # noqa: E402
    AsyncAxonPushCallbackHandler,
    AxonPushCallbackHandler,
    get_langchain_handler,
)

from .conftest import FakeAsyncClient, FakeSyncClient  # noqa: E402


class TestSyncHandler:
    def test_chain_start_emits_agent_start(self, fake_sync_client: FakeSyncClient) -> None:
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        run_id = uuid.uuid4()
        h.on_chain_start({"name": "MyChain"}, {"q": "hi"}, run_id=run_id)
        assert len(fake_sync_client.events.calls) == 1
        call = fake_sync_client.events.calls[0]
        assert call["identifier"] == "chain.start"
        assert call["event_type"].value == "agent.start"
        assert call["channel_id"] == "ch_x"
        assert call["span_id"] == str(run_id)
        assert call["metadata"]["langchain_run_id"] == str(run_id)

    def test_events_carry_the_agent_name(self, fake_sync_client: FakeSyncClient) -> None:
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", agent_id="support", mode="sync")
        h.on_chain_start({"name": "MyChain"}, {"q": "hi"}, run_id=uuid.uuid4())
        assert fake_sync_client.events.calls[0]["agent_name"] == "support"

    def test_parent_run_id_becomes_parent_span_id(self, fake_sync_client: FakeSyncClient) -> None:
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        run_id = uuid.uuid4()
        parent_run_id = uuid.uuid4()
        h.on_chain_start({"name": "Sub"}, {}, run_id=run_id, parent_run_id=parent_run_id)
        call = fake_sync_client.events.calls[0]
        assert call["parent_span_id"] == str(parent_run_id)
        assert call["metadata"]["langchain_parent_run_id"] == str(parent_run_id)

    def test_chain_error_emits_agent_error(self, fake_sync_client: FakeSyncClient) -> None:
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        h.on_chain_error(ValueError("nope"), run_id=uuid.uuid4())
        call = fake_sync_client.events.calls[0]
        assert call["identifier"] == "chain.error"
        assert call["event_type"].value == "agent.error"
        assert call["payload"]["error_type"] == "ValueError"
        assert call["payload"]["error"] == "nope"

    def test_tool_start_emits_tool_call(self, fake_sync_client: FakeSyncClient) -> None:
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        h.on_tool_start({"name": "search"}, "q", run_id=uuid.uuid4())
        call = fake_sync_client.events.calls[0]
        assert call["identifier"] == "tool.search.start"
        assert call["event_type"].value == "agent.tool_call.start"

    @pytest.mark.parametrize("token", ["hello", [{"type": "text", "text": "hello"}]])
    def test_llm_token_event(self, fake_sync_client: FakeSyncClient, token) -> None:
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        h.on_llm_new_token(token, run_id=uuid.uuid4())
        assert fake_sync_client.events.calls[0]["event_type"].value == "agent.llm.token"
        assert fake_sync_client.events.calls[0]["payload"]["token"] == token

    def test_publish_failure_swallowed(self, fake_sync_client: FakeSyncClient) -> None:
        fake_sync_client.events.exception = RuntimeError("nope")
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        h.on_chain_start({"name": "x"}, {}, run_id=uuid.uuid4())

    def test_int_channel_id_warns(self, fake_sync_client: FakeSyncClient) -> None:
        with pytest.warns(DeprecationWarning):
            h = AxonPushCallbackHandler(fake_sync_client, 99, mode="sync")
        h.on_chain_start({"name": "x"}, {}, run_id=uuid.uuid4())
        assert fake_sync_client.events.calls[0]["channel_id"] == "99"

    def test_chain_start_falls_back_to_kwargs_name_for_langgraph(
        self, fake_sync_client: FakeSyncClient
    ) -> None:
        # LangGraph passes serialized={} and exposes the node identity via
        # kwargs["name"] + kwargs["metadata"]["langgraph_node"]. The SDK must
        # surface that — pre-0.0.13 it emitted "unknown".
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        h.on_chain_start(
            {},
            {"messages": []},
            run_id=uuid.uuid4(),
            name="researcher",
            metadata={"langgraph_node": "researcher", "langgraph_step": 3},
            tags=["graph:my_graph"],
        )
        call = fake_sync_client.events.calls[0]
        assert call["payload"]["chain_type"] == "researcher"
        assert call["metadata"]["langgraph_node"] == "researcher"
        assert call["metadata"]["langgraph_step"] == 3
        assert call["metadata"]["tags"] == ["graph:my_graph"]

    def test_llm_start_uses_invocation_params_model(self, fake_sync_client: FakeSyncClient) -> None:
        # serialized.name is the wrapper class ("ChatOpenAI"); the real model
        # id is in invocation_params (or serialized.kwargs.model). Pre-0.0.13
        # the trace would just show "ChatOpenAI".
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        h.on_llm_start(
            {"name": "ChatOpenAI", "kwargs": {"model_name": "gpt-4o-mini"}},
            ["hi"],
            run_id=uuid.uuid4(),
            invocation_params={"model": "gpt-4o-mini-2024-07-18"},
        )
        call = fake_sync_client.events.calls[0]
        assert call["payload"]["model"] == "gpt-4o-mini-2024-07-18"
        assert call["payload"]["gen_ai.input.messages"] == [
            {"role": "user", "parts": [{"type": "text", "content": "hi"}]}
        ]

    def test_chat_model_round_trip_sends_full_semconv_content(
        self, fake_sync_client: FakeSyncClient
    ) -> None:
        from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
        from langchain_core.outputs import ChatGeneration, LLMResult

        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        question = "q" * 3000
        tool = {"type": "function", "function": {"name": "search", "parameters": {}}}
        h.on_chat_model_start(
            {"name": "ChatOpenAI"},
            [[SystemMessage(content="be brief"), HumanMessage(content=question)]],
            run_id=uuid.uuid4(),
            invocation_params={"model": "gpt-4o", "tools": [tool]},
        )
        answer = AIMessage(
            content="a" * 3000,
            tool_calls=[{"name": "search", "args": {"q": "x"}, "id": "call_1"}],
            usage_metadata={"input_tokens": 7, "output_tokens": 9, "total_tokens": 16},
            response_metadata={"finish_reason": "tool_calls"},
        )
        h.on_llm_end(LLMResult(generations=[[ChatGeneration(message=answer)]]), run_id=uuid.uuid4())
        start, end = (c["payload"] for c in fake_sync_client.events.calls)
        assert start["gen_ai.operation.name"] == "chat"
        assert start["gen_ai.request.model"] == "gpt-4o"
        assert start["gen_ai.system_instructions"] == [{"type": "text", "content": "be brief"}]
        assert start["gen_ai.input.messages"] == [
            {"role": "user", "parts": [{"type": "text", "content": question}]}
        ]
        assert start["gen_ai.tool.definitions"] == [
            {"type": "function", "name": "search", "description": None, "parameters": {}}
        ]
        assert end["gen_ai.output.messages"] == [
            {
                "role": "assistant",
                "parts": [
                    {"type": "text", "content": "a" * 3000},
                    {
                        "type": "tool_call",
                        "id": "call_1",
                        "name": "search",
                        "arguments": {"q": "x"},
                    },
                ],
                "finish_reason": "tool_calls",
            }
        ]
        assert end["gen_ai.usage.input_tokens"] == 7
        assert end["gen_ai.usage.output_tokens"] == 9

    def test_tool_arguments_and_result_are_sent_in_full(
        self, fake_sync_client: FakeSyncClient
    ) -> None:
        h = AxonPushCallbackHandler(fake_sync_client, "ch_x", mode="sync")
        arguments = '{"q": "' + "x" * 3000 + '"}'
        h.on_tool_start({"name": "search"}, arguments, run_id=uuid.uuid4())
        h.on_tool_end("r" * 3000, run_id=uuid.uuid4())
        start, end = (c["payload"] for c in fake_sync_client.events.calls)
        assert start["gen_ai.tool.name"] == "search"
        assert start["gen_ai.tool.call.arguments"] == {"q": "x" * 3000}
        assert end["gen_ai.tool.call.result"] == "r" * 3000


class TestAsyncHandler:
    async def test_chain_start_via_background_publisher(
        self, fake_async_client: FakeAsyncClient
    ) -> None:
        h = AsyncAxonPushCallbackHandler(fake_async_client, "ch_x", mode="background")
        run_id = uuid.uuid4()
        await h.on_chain_start({"name": "X"}, {}, run_id=run_id)
        await h.aflush(timeout=1.0)
        assert len(fake_async_client.events.calls) == 1
        assert fake_async_client.events.calls[0]["span_id"] == str(run_id)
        await h.aclose()

    async def test_parent_run_id_propagated_async(self, fake_async_client: FakeAsyncClient) -> None:
        h = AsyncAxonPushCallbackHandler(fake_async_client, "ch_x", mode="background")
        parent = uuid.uuid4()
        await h.on_chain_start({"name": "x"}, {}, run_id=uuid.uuid4(), parent_run_id=parent)
        await h.aflush(timeout=1.0)
        assert fake_async_client.events.calls[0]["parent_span_id"] == str(parent)
        await h.aclose()


class TestFactory:
    def test_picks_sync_for_sync_client(self, fake_sync_client: FakeSyncClient) -> None:
        h = get_langchain_handler(fake_sync_client, "ch_x", mode="sync")
        assert isinstance(h, AxonPushCallbackHandler)
