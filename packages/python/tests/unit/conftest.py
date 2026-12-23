from __future__ import annotations

from collections.abc import Iterator

import pytest

from axonpush._failures import _publish_losses


@pytest.fixture(autouse=True)
def _reset_publish_failure_cache() -> Iterator[None]:
    """The failure log is rate limited per process; isolate it between tests."""
    _publish_losses.clear()
    yield
    _publish_losses.clear()
