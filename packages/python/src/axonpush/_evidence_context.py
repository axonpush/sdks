"""Task identity follows async flows without sharing state between requests."""

from __future__ import annotations

from collections.abc import Iterator
from contextvars import ContextVar
from itertools import count
from typing import Any


class TaskScope(tuple[str, str | None]):
    """Task identity plus the per-task run sequence counter."""

    _run_seq: Iterator[int]

    def __new__(cls, task_id: str, parent_id: str | None = None) -> TaskScope:
        scope = super().__new__(cls, (task_id, parent_id))
        scope._run_seq = count(1)
        return scope


current_task: ContextVar[TaskScope | tuple[str, str | None] | None] = ContextVar(
    "axonpush_task", default=None
)


def _scope() -> TaskScope | None:
    task = current_task.get()
    if task is None:
        return None
    if isinstance(task, TaskScope):
        return task
    scope = TaskScope(task[0], task[1] if len(task) > 1 else None)
    current_task.set(scope)
    return scope


def task_metadata() -> dict[str, Any]:
    task = _scope()
    if task is None:
        return {}
    result: dict[str, Any] = {"axonpush.task_id": task[0], "axonpush.run_seq": next(task._run_seq)}
    if task[1]:
        result["axonpush.parent_task_id"] = task[1]
    return result


def capture_task(params: dict[str, Any]) -> dict[str, Any]:
    """Snapshot identity before a thread, background task or Redis handoff."""
    existing = params.get("metadata") or {}
    if "axonpush.run_seq" in existing:
        return params
    metadata = task_metadata()
    if not metadata:
        return params
    return {**params, "metadata": {**metadata, **existing}}


__all__ = ["TaskScope", "capture_task", "current_task", "task_metadata"]
