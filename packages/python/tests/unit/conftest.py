from __future__ import annotations

from collections.abc import Iterator

import pytest

from axonpush._failures import _publish_failure_last_warn


@pytest.fixture(autouse=True)
def _reset_publish_failure_cache() -> Iterator[None]:
    """The failure log is rate limited per process; isolate it between tests."""
    _publish_failure_last_warn.clear()
    yield
    _publish_failure_last_warn.clear()
