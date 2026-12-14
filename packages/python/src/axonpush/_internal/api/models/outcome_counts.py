from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OutcomeCounts")


@_attrs_define
class OutcomeCounts:
    """
    Attributes:
        confirmed (int):
        could_not_be_confirmed (int):
        no_result (int):
        not_completed (int):
        pending (int):
        total (int):
    """

    confirmed: int
    could_not_be_confirmed: int
    no_result: int
    not_completed: int
    pending: int
    total: int

    def to_dict(self) -> dict[str, Any]:
        confirmed = self.confirmed

        could_not_be_confirmed = self.could_not_be_confirmed

        no_result = self.no_result

        not_completed = self.not_completed

        pending = self.pending

        total = self.total

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "confirmed": confirmed,
                "couldNotBeConfirmed": could_not_be_confirmed,
                "noResult": no_result,
                "notCompleted": not_completed,
                "pending": pending,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirmed = d.pop("confirmed")

        could_not_be_confirmed = d.pop("couldNotBeConfirmed")

        no_result = d.pop("noResult")

        not_completed = d.pop("notCompleted")

        pending = d.pop("pending")

        total = d.pop("total")

        outcome_counts = cls(
            confirmed=confirmed,
            could_not_be_confirmed=could_not_be_confirmed,
            no_result=no_result,
            not_completed=not_completed,
            pending=pending,
            total=total,
        )

        return outcome_counts
