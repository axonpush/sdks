from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JobResultCounts")


@_attrs_define
class JobResultCounts:
    """
    Attributes:
        cancelled (int):
        degraded (int): Finished, but with a fallback or a weaker result
        failed (int):
        rejected (int):
        running (int):
        skipped (int):
        succeeded (int):
        waiting (int): Put off to a later attempt
    """

    cancelled: int
    degraded: int
    failed: int
    rejected: int
    running: int
    skipped: int
    succeeded: int
    waiting: int

    def to_dict(self) -> dict[str, Any]:
        cancelled = self.cancelled

        degraded = self.degraded

        failed = self.failed

        rejected = self.rejected

        running = self.running

        skipped = self.skipped

        succeeded = self.succeeded

        waiting = self.waiting

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cancelled": cancelled,
                "degraded": degraded,
                "failed": failed,
                "rejected": rejected,
                "running": running,
                "skipped": skipped,
                "succeeded": succeeded,
                "waiting": waiting,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cancelled = d.pop("cancelled")

        degraded = d.pop("degraded")

        failed = d.pop("failed")

        rejected = d.pop("rejected")

        running = d.pop("running")

        skipped = d.pop("skipped")

        succeeded = d.pop("succeeded")

        waiting = d.pop("waiting")

        job_result_counts = cls(
            cancelled=cancelled,
            degraded=degraded,
            failed=failed,
            rejected=rejected,
            running=running,
            skipped=skipped,
            succeeded=succeeded,
            waiting=waiting,
        )

        return job_result_counts
