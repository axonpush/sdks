from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.score_summary_labels import ScoreSummaryLabels


T = TypeVar("T", bound="ScoreSummary")


@_attrs_define
class ScoreSummary:
    """
    Attributes:
        count (int):
        mean (float):
        labels (ScoreSummaryLabels | Unset):
    """

    count: int
    mean: float
    labels: ScoreSummaryLabels | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.score_summary_labels import ScoreSummaryLabels

        count = self.count

        mean = self.mean

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "mean": mean,
            }
        )
        if labels is not UNSET:
            field_dict["labels"] = labels

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.score_summary_labels import ScoreSummaryLabels

        d = dict(src_dict)
        count = d.pop("count")

        mean = d.pop("mean")

        _labels = d.pop("labels", UNSET)
        labels: ScoreSummaryLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = ScoreSummaryLabels.from_dict(_labels)

        score_summary = cls(
            count=count,
            mean=mean,
            labels=labels,
        )

        return score_summary
