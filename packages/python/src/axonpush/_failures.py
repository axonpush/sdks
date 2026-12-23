"""Rate-limited reporting of telemetry that did not reach the server."""

from __future__ import annotations

import logging
import time

_logger = logging.getLogger("axonpush.publisher")

PUBLISH_FAILURE_WARN_INTERVAL_S = 60.0

_publish_failure_last_warn: dict[tuple[str | None, int | None], float] = {}


def _log_publish_failure(exc: BaseException, lost: int = 1) -> None:
    """Log lost telemetry, at most once a minute per (code, status) pair.

    A 4xx other than 429 is a configuration mistake that will not fix itself, so
    it is an ERROR. Everything else is a WARNING.
    """
    from axonpush.exceptions import AxonPushError, ValidationError

    known = isinstance(exc, AxonPushError)
    code = getattr(exc, "code", None) if known else None
    status = getattr(exc, "status_code", None) if known else None
    key = (code, status)

    now = time.monotonic()
    last = _publish_failure_last_warn.get(key)
    if last is not None and now - last < PUBLISH_FAILURE_WARN_INTERVAL_S:
        return
    _publish_failure_last_warn[key] = now

    records = "1 record" if lost == 1 else f"{lost} records"
    if isinstance(exc, ValidationError) or (
        isinstance(status, int) and 400 <= status < 500 and status != 429
    ):
        hint = getattr(exc, "hint", None)
        _logger.error(
            "axonpush publish rejected by server: %s%s [code=%s status=%s], %s lost. "
            "This is a configuration error: events from this client will keep being "
            "rejected until you fix it.",
            exc,
            f" (hint: {hint})" if hint else "",
            code,
            status,
            records,
        )
        return
    _logger.warning(
        "axonpush publish failed: %s, %s lost. Repeats are logged at most once a minute.",
        exc,
        records,
    )
