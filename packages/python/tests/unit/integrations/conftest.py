"""Shared fixtures for integration unit tests.

Duck-typed FakeSyncClient/FakeAsyncClient instances record events.publish calls
without HTTP, keeping integration behavior independent from transport tests.
"""

from __future__ import annotations

import inspect
import threading
from typing import Any, Dict, List

import pytest

from axonpush.resources.events import AsyncEvents, Events

_SYNC_PUBLISH = inspect.signature(Events.publish)
_ASYNC_PUBLISH = inspect.signature(AsyncEvents.publish)


class _FakeSyncEvents:
    def __init__(self) -> None:
        self.calls: List[Dict[str, Any]] = []
        self.exception: BaseException | None = None
        self._lock = threading.Lock()

    def publish(self, **kwargs: Any) -> Dict[str, Any]:
        _SYNC_PUBLISH.bind(self, **kwargs)
        with self._lock:
            self.calls.append(kwargs)
            if self.exception is not None:
                raise self.exception
        return {"id": len(self.calls), **kwargs}


class FakeSyncClient:
    """Duck-typed stand-in for :class:`axonpush.AxonPush`."""

    def __init__(self) -> None:
        self.events = _FakeSyncEvents()


class _FakeAsyncEvents:
    def __init__(self) -> None:
        self.calls: List[Dict[str, Any]] = []
        self.exception: BaseException | None = None

    async def publish(self, **kwargs: Any) -> Dict[str, Any]:
        _ASYNC_PUBLISH.bind(self, **kwargs)
        self.calls.append(kwargs)
        if self.exception is not None:
            raise self.exception
        return {"id": len(self.calls), **kwargs}


class FakeAsyncClient:
    """Duck-typed stand-in for :class:`axonpush.AsyncAxonPush`."""

    def __init__(self) -> None:
        self.events = _FakeAsyncEvents()


@pytest.fixture()
def fake_sync_client() -> FakeSyncClient:
    return FakeSyncClient()


@pytest.fixture()
def fake_async_client() -> FakeAsyncClient:
    return FakeAsyncClient()
