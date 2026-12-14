from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.outcome_counts import OutcomeCounts


T = TypeVar("T", bound="WorkflowOutcomes")


@_attrs_define
class WorkflowOutcomes:
    """
    Attributes:
        counts (OutcomeCounts):
        workflow (str):
    """

    counts: OutcomeCounts
    workflow: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.outcome_counts import OutcomeCounts

        counts = self.counts.to_dict()

        workflow = self.workflow

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "counts": counts,
                "workflow": workflow,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outcome_counts import OutcomeCounts

        d = dict(src_dict)
        counts = OutcomeCounts.from_dict(d.pop("counts"))

        workflow = d.pop("workflow")

        workflow_outcomes = cls(
            counts=counts,
            workflow=workflow,
        )

        return workflow_outcomes
