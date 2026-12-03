"""Standard exception attributes shared by framework and logging adapters."""

from __future__ import annotations

import sys
import traceback
from types import TracebackType
from typing import Any


class _UseExceptionTraceback:
    pass


_USE_EXCEPTION_TRACEBACK = _UseExceptionTraceback()


def _formatted_stack(error: BaseException, tb: TracebackType | None) -> str:
    # Only strings enter the queue, never the exception, traceback or locals.
    formatted = traceback.TracebackException(
        type(error), error, tb, lookup_lines=False, capture_locals=False, compact=True
    )
    return "".join(formatted.format(chain=True))


def exception_attributes(
    error: BaseException,
    tb: TracebackType | None | _UseExceptionTraceback = _USE_EXCEPTION_TRACEBACK,
) -> dict[str, Any]:
    attributes: dict[str, Any] = {
        "exception.type": type(error).__name__,
    }
    try:
        attributes["exception.message"] = str(error)
    except Exception:
        pass  # A custom exception formatter must not break the caller's logger.
    try:
        captured = error.__traceback__ if isinstance(tb, _UseExceptionTraceback) else tb
        if captured is not None or error.__cause__ is not None or error.__context__ is not None:
            attributes["exception.stacktrace"] = _formatted_stack(error, captured)
    except Exception:
        pass
    return attributes


def exc_info_attributes(value: Any) -> dict[str, Any]:
    if value is True:
        value = sys.exc_info()
    if isinstance(value, BaseException):
        return exception_attributes(value)
    if isinstance(value, tuple) and len(value) == 3 and isinstance(value[1], BaseException):
        return exception_attributes(value[1], value[2])
    return {}


def exception_payload(error: BaseException) -> dict[str, Any]:
    """Legacy framework error fields alongside the standard attributes."""
    attributes = exception_attributes(error)
    return {
        "error": attributes.get("exception.message", ""),
        "error_type": attributes.get("exception.type", ""),
        "attributes": attributes,
    }
