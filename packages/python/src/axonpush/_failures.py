"""Counting and reporting of telemetry that did not reach the server."""

from __future__ import annotations

import logging
import os
import threading
import time
import weakref
from collections.abc import Hashable
from dataclasses import dataclass
from datetime import datetime, timezone

_logger = logging.getLogger("axonpush.publisher")

PUBLISH_FAILURE_WARN_INTERVAL_S = 60.0

_LIVE_LOGS: "weakref.WeakSet[LossLog]" = weakref.WeakSet()


@dataclass
class _Pending:
    message: str
    level: int
    count: int
    first: float
    last: float


def _utc(seconds: float) -> str:
    return datetime.fromtimestamp(seconds, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class LossLog:
    """Counts lost items and logs one line per cause and interval.

    The first loss after a quiet interval is logged at once. Later ones are
    added up and logged together when the interval ends, so every lost item
    appears in exactly one line.
    """

    def __init__(self, logger: logging.Logger, what: str, interval: float) -> None:
        self._logger = logger
        self._what = what
        self._interval = interval
        self.clear()
        _LIVE_LOGS.add(self)

    def clear(self) -> None:
        self._lock = threading.Lock()
        self._pending: dict[Hashable, _Pending] = {}
        self._logged_at: dict[Hashable, float] = {}
        self._timer: threading.Timer | None = None
        self._timer_due = 0.0
        self.total = 0

    def add(
        self,
        cause: Hashable,
        message: str,
        count: int = 1,
        *,
        first: float | None = None,
        last: float | None = None,
        level: int = logging.WARNING,
    ) -> None:
        """Count ``count`` items from between ``first`` and ``last`` (Unix time) as lost."""
        if count <= 0:
            return
        now = time.time()
        first = now if first is None else first
        last = first if last is None else last
        with self._lock:
            self.total += count
            entry = self._pending.get(cause)
            if entry is None:
                self._pending[cause] = _Pending(message, level, count, first, last)
            else:
                entry.message, entry.level = message, level
                entry.count += count
                entry.first, entry.last = min(entry.first, first), max(entry.last, last)
            lines = self._take([cause]) if self._due(cause) <= time.monotonic() else []
            self._schedule()
        self._write(lines)

    def report(self) -> None:
        """Log every loss that is still waiting for its interval to end."""
        with self._lock:
            lines = self._take(list(self._pending))
            self._schedule()
        self._write(lines)

    def _report_due(self) -> None:
        with self._lock:
            if self._timer is threading.current_thread():
                self._timer = None
            now = time.monotonic()
            lines = self._take([cause for cause in self._pending if self._due(cause) <= now])
            self._schedule()
        self._write(lines)

    def _due(self, cause: Hashable) -> float:
        """When the next line for ``cause`` may be logged, on the monotonic clock."""
        logged_at = self._logged_at.get(cause)
        return 0.0 if logged_at is None else logged_at + self._interval

    def _schedule(self) -> None:
        """Keep one timer, set for the pending cause whose interval ends first."""
        due = min(map(self._due, self._pending), default=None)
        if self._timer is not None:
            if due is not None and self._timer_due <= due:
                return
            self._timer.cancel()
            self._timer = None
        if due is None:
            return
        timer = threading.Timer(max(0.0, due - time.monotonic()), self._report_due)
        timer.daemon = True
        try:
            timer.start()
        except RuntimeError:
            # No new threads late in interpreter shutdown; exit reports the rest.
            return
        self._timer, self._timer_due = timer, due

    def _take(self, causes: list[Hashable]) -> list[_Pending]:
        now = time.monotonic()
        for cause in causes:
            self._logged_at[cause] = now
        return [self._pending.pop(cause) for cause in causes]

    def _write(self, lines: list[_Pending]) -> None:
        for line in lines:
            first, last = _utc(line.first), _utc(line.last)
            self._logger.log(
                line.level,
                "%s. %d %s%s lost %s",
                line.message,
                line.count,
                self._what,
                "" if line.count == 1 else "s",
                f"at {first}" if first == last else f"between {first} and {last}",
            )


def report_losses() -> None:
    """Log the losses that no line has covered yet. Called at exit."""
    for log in list(_LIVE_LOGS):
        log.report()


def _clear_after_fork() -> None:
    for log in list(_LIVE_LOGS):
        log.clear()


if hasattr(os, "register_at_fork"):
    os.register_at_fork(after_in_child=_clear_after_fork)

_publish_losses = LossLog(_logger, "record", PUBLISH_FAILURE_WARN_INTERVAL_S)


def _log_publish_failure(
    exc: BaseException, lost: int = 1, first: float | None = None, last: float | None = None
) -> None:
    """Report lost telemetry, one line a minute per (code, status) pair.

    A 4xx other than 429 is a configuration mistake that will not fix itself, so
    it is an ERROR. Everything else is a WARNING.
    """
    from axonpush.exceptions import AxonPushError, ValidationError

    known = isinstance(exc, AxonPushError)
    code = getattr(exc, "code", None) if known else None
    status = getattr(exc, "status_code", None) if known else None
    level = logging.WARNING
    message = f"axonpush publish failed: {exc}"
    if isinstance(exc, ValidationError) or (
        isinstance(status, int) and 400 <= status < 500 and status != 429
    ):
        level = logging.ERROR
        hint = getattr(exc, "hint", None)
        message = (
            f"axonpush publish rejected by server: {exc}{f' (hint: {hint})' if hint else ''} "
            f"[code={code} status={status}]. This is a configuration error: events from this "
            "client will keep being rejected until you fix it"
        )
    _publish_losses.add((code, status), message, lost, first=first, last=last, level=level)
