from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QueueProgress")


@_attrs_define
class QueueProgress:
    """
    Attributes:
        completed (int):
        mine_remaining (int):
        mine_reviewed (int):
        pending (int):
        total (int):
    """

    completed: int
    mine_remaining: int
    mine_reviewed: int
    pending: int
    total: int

    def to_dict(self) -> dict[str, Any]:
        completed = self.completed

        mine_remaining = self.mine_remaining

        mine_reviewed = self.mine_reviewed

        pending = self.pending

        total = self.total

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "completed": completed,
                "mineRemaining": mine_remaining,
                "mineReviewed": mine_reviewed,
                "pending": pending,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        completed = d.pop("completed")

        mine_remaining = d.pop("mineRemaining")

        mine_reviewed = d.pop("mineReviewed")

        pending = d.pop("pending")

        total = d.pop("total")

        queue_progress = cls(
            completed=completed,
            mine_remaining=mine_remaining,
            mine_reviewed=mine_reviewed,
            pending=pending,
            total=total,
        )

        return queue_progress
