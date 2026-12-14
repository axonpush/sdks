from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.outcome_counts import OutcomeCounts
    from ..models.workflow_outcomes import WorkflowOutcomes


T = TypeVar("T", bound="Outcomes")


@_attrs_define
class Outcomes:
    """
    Attributes:
        counts (OutcomeCounts):
        workflows (list[WorkflowOutcomes] | None):
    """

    counts: OutcomeCounts
    workflows: list[WorkflowOutcomes] | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.outcome_counts import OutcomeCounts
        from ..models.workflow_outcomes import WorkflowOutcomes

        counts = self.counts.to_dict()

        workflows: list[dict[str, Any]] | None
        if isinstance(self.workflows, list):
            workflows = []
            for workflows_type_0_item_data in self.workflows:
                workflows_type_0_item = workflows_type_0_item_data.to_dict()
                workflows.append(workflows_type_0_item)

        else:
            workflows = self.workflows

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "counts": counts,
                "workflows": workflows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outcome_counts import OutcomeCounts
        from ..models.workflow_outcomes import WorkflowOutcomes

        d = dict(src_dict)
        counts = OutcomeCounts.from_dict(d.pop("counts"))

        def _parse_workflows(data: object) -> list[WorkflowOutcomes] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                workflows_type_0 = []
                _workflows_type_0 = data
                for workflows_type_0_item_data in _workflows_type_0:
                    workflows_type_0_item = WorkflowOutcomes.from_dict(
                        workflows_type_0_item_data
                    )

                    workflows_type_0.append(workflows_type_0_item)

                return workflows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WorkflowOutcomes] | None, data)

        workflows = _parse_workflows(d.pop("workflows"))

        outcomes = cls(
            counts=counts,
            workflows=workflows,
        )

        return outcomes
