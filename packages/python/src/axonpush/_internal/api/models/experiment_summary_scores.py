from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.score_summary import ScoreSummary


T = TypeVar("T", bound="ExperimentSummaryScores")


@_attrs_define
class ExperimentSummaryScores:
    """ """

    additional_properties: dict[str, ScoreSummary] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.score_summary import ScoreSummary

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.score_summary import ScoreSummary

        d = dict(src_dict)
        experiment_summary_scores = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ScoreSummary.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        experiment_summary_scores.additional_properties = additional_properties
        return experiment_summary_scores

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ScoreSummary:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ScoreSummary) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
