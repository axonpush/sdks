"""Unit tests for the OpenAI Agents SDK hooks."""

from __future__ import annotations

import pytest

pytest.importorskip("agents")

from axonpush.integrations.openai_agents import AxonPushRunHooks  # noqa: E402

from .conftest import FakeAsyncClient  # noqa: E402


class _FakeAgent:
    def __init__(self, name: str, model: object = None) -> None:
        self.name = name
        self.model = model


class _FakeTool:
    def __init__(self, name: str) -> None:
        self.name = name


class _Ctx:
    """Stand-in for ``RunContextWrapper``; the integration just passes it through."""


class TestRunHooks:
    async def test_on_agent_start(self, fake_async_client: FakeAsyncClient) -> None:
        hooks = AxonPushRunHooks(fake_async_client, "ch_x", mode="background")
        await hooks.on_agent_start(_Ctx(), _FakeAgent("planner", "gpt-4"))
        await hooks.flush(timeout=1.0)
        call = fake_async_client.events.calls[0]
        assert call["identifier"] == "agent.run.start"
        assert call["event_type"].value == "agent.start"
        assert call["agent_id"] == "planner"
        assert call["agent_name"] == "planner"
        assert call["payload"]["model"] == "gpt-4"
        await hooks.close()

    async def test_model_objects_are_sent_by_name(self, fake_async_client: FakeAsyncClient) -> None:
        class _Model:
            model = "gpt-5-mini"

        hooks = AxonPushRunHooks(fake_async_client, "ch_x", mode="background")
        await hooks.on_agent_start(_Ctx(), _FakeAgent("planner", _Model()))
        await hooks.flush(timeout=1.0)
        assert fake_async_client.events.calls[0]["payload"]["model"] == "gpt-5-mini"
        await hooks.close()

    async def test_on_tool_start_and_end(self, fake_async_client: FakeAsyncClient) -> None:
        hooks = AxonPushRunHooks(fake_async_client, "ch_x", mode="background")
        agent = _FakeAgent("a")
        tool = _FakeTool("search")
        await hooks.on_tool_start(_Ctx(), agent, tool)
        await hooks.on_tool_end(_Ctx(), agent, tool, "result")
        await hooks.flush(timeout=1.0)
        ids = [c["identifier"] for c in fake_async_client.events.calls]
        assert "tool.search.start" in ids
        assert "tool.search.end" in ids
        await hooks.close()

    async def test_llm_and_tool_content_is_sent_in_full(
        self, fake_async_client: FakeAsyncClient
    ) -> None:
        from types import SimpleNamespace

        from openai.types.responses import ResponseOutputMessage, ResponseOutputText

        hooks = AxonPushRunHooks(fake_async_client, "ch_x", mode="background")
        agent = _FakeAgent("a", "gpt-4o")
        question = "q" * 3000
        await hooks.on_llm_start(_Ctx(), agent, "be brief", [{"role": "user", "content": question}])
        output = ResponseOutputMessage(
            id="m1",
            type="message",
            role="assistant",
            status="completed",
            content=[ResponseOutputText(type="output_text", text="a" * 3000, annotations=[])],
        )
        usage = {"input_tokens": 4, "output_tokens": 6, "total_tokens": 10}
        await hooks.on_llm_end(
            _Ctx(), agent, SimpleNamespace(output=[output], usage=usage, response_id="r1")
        )
        ctx = SimpleNamespace(
            tool_name="search",
            tool_call_id="call_1",
            tool_arguments='{"q": "' + "x" * 3000 + '"}',
        )
        tool = _FakeTool("search")
        await hooks.on_tool_start(ctx, agent, tool)
        await hooks.on_tool_end(ctx, agent, tool, "r" * 3000)
        await hooks.flush(timeout=1.0)
        calls = {c["identifier"]: c["payload"] for c in fake_async_client.events.calls}
        start = calls["llm.start"]
        assert start["gen_ai.request.model"] == "gpt-4o"
        assert start["gen_ai.system_instructions"] == [{"type": "text", "content": "be brief"}]
        assert start["gen_ai.input.messages"] == [
            {"role": "user", "parts": [{"type": "text", "content": question}]}
        ]
        end = calls["llm.end"]
        assert end["gen_ai.output.messages"][0]["parts"] == [
            {"type": "text", "content": "a" * 3000}
        ]
        assert end["gen_ai.usage.input_tokens"] == 4
        assert end["gen_ai.usage.output_tokens"] == 6
        assert calls["tool.search.start"]["gen_ai.tool.call.id"] == "call_1"
        assert calls["tool.search.start"]["gen_ai.tool.call.arguments"] == {"q": "x" * 3000}
        assert calls["tool.search.end"]["gen_ai.tool.call.result"] == "r" * 3000
        await hooks.close()

    async def test_on_handoff(self, fake_async_client: FakeAsyncClient) -> None:
        hooks = AxonPushRunHooks(fake_async_client, "ch_x", mode="background")
        await hooks.on_handoff(_Ctx(), _FakeAgent("a"), _FakeAgent("b"))
        await hooks.flush(timeout=1.0)
        call = fake_async_client.events.calls[0]
        assert call["event_type"].value == "agent.handoff"
        assert call["payload"]["from_agent"] == "a"
        assert call["payload"]["to_agent"] == "b"
        await hooks.close()

    async def test_int_channel_id_warns(self, fake_async_client: FakeAsyncClient) -> None:
        with pytest.warns(DeprecationWarning):
            hooks = AxonPushRunHooks(fake_async_client, 99, mode="background")
        await hooks.close()
