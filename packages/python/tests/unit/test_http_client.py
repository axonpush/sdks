"""``http_client=`` borrows the caller's httpx client."""

from __future__ import annotations

import asyncio
import json
from typing import Any

import httpx
import pytest

from axonpush import AsyncAxonPush, AuthenticationError, AxonPush, AxonPushError

OPTIONS: dict[str, Any] = {
    "base_url": "http://borrowed.example.test/api",
    "api_key": "ak_synthetic",
    "environment": "dev",
    "max_retries": 0,
    "fail_open": False,
}


def _answer(request: httpx.Request) -> httpx.Response:
    return httpx.Response(202, json={"eventId": "e1", "status": "accepted"})


def test_sync_client_is_used_untouched_and_left_open() -> None:
    seen: list[httpx.Request] = []
    hooked: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return _answer(request)

    http = httpx.Client(
        transport=httpx.MockTransport(handler),
        base_url="http://elsewhere.example.test",
        auth=("user", "password"),
        headers={"x-caller": "kept"},
        event_hooks={"request": [lambda r: hooked.append(r.url.path)], "response": []},
    )
    with AxonPush(**OPTIONS, http_client=http) as client:
        ack = client.events.publish("e", {"a": 1}, "ch", environment="staging")
    assert ack is not None
    request = seen[0]
    assert str(request.url) == "http://borrowed.example.test/api/event"
    assert request.headers["x-axonpush-api-key"] == "ak_synthetic"
    assert request.headers["x-axonpush-environment"] == "staging"
    assert request.headers["x-caller"] == "kept"
    assert "authorization" not in request.headers
    assert json.loads(request.content)["payload"] == {"a": 1}
    assert hooked == ["/api/event"]
    assert not http.is_closed
    assert "x-axonpush-api-key" not in http.headers
    http.close()


def test_errors_are_mapped_and_redirects_refused() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/apps"):
            return httpx.Response(401, json={"title": "bad key"})
        return httpx.Response(307, headers={"Location": "http://stolen.example.test"})

    http = httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=True)
    client = AxonPush(**OPTIONS, http_client=http)
    with pytest.raises(AuthenticationError, match="bad key"):
        client.apps.list()
    with pytest.raises(AxonPushError):
        client.traces.list()
    http.close()


def test_async_client_is_shared_and_left_open() -> None:
    seen: list[str] = []

    async def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request.headers["x-axonpush-api-key"])
        return _answer(request)

    async def main() -> None:
        http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
        async with AsyncAxonPush(**OPTIONS, http_client=http) as client:
            assert client.http is client.http
            await asyncio.gather(*(client.events.publish("e", {}, "ch") for _ in range(3)))
        assert not http.is_closed
        await http.aclose()

    asyncio.run(main())
    assert seen == ["ak_synthetic"] * 3


async def test_event_hooks_on_the_sdk_client_still_work() -> None:
    """Nova replaces the inner client to add hooks; that has to keep working."""
    client = AsyncAxonPush(**OPTIONS)
    current = client.http.get_async_httpx_client()
    statuses: list[int] = []

    async def note(response: httpx.Response) -> None:
        statuses.append(response.status_code)

    client.http.set_async_httpx_client(
        httpx.AsyncClient(
            base_url=current.base_url,
            headers=current.headers,
            transport=httpx.MockTransport(_answer),
            event_hooks={
                "request": current.event_hooks["request"],
                "response": [note, *current.event_hooks["response"]],
            },
        )
    )
    assert await client.events.publish("e", {}, "ch") is not None
    assert statuses == [202]
    await client.close()
