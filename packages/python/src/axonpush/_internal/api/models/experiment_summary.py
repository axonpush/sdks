from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.experiment_summary_scores import ExperimentSummaryScores
    from ..models.latency_summary import LatencySummary


T = TypeVar("T", bound="ExperimentSummary")


@_attrs_define
class ExperimentSummary:
    """
    Attributes:
        input_tokens (int):
        latency_ms (LatencySummary):
        output_tokens (int):
        scores (ExperimentSummaryScores):
    """

    input_tokens: int
    latency_ms: LatencySummary
    output_tokens: int
    scores: ExperimentSummaryScores

    def to_dict(self) -> dict[str, Any]:
        from ..models.experiment_summary_scores import ExperimentSummaryScores
        from ..models.latency_summary import LatencySummary

        input_tokens = self.input_tokens

        latency_ms = self.latency_ms.to_dict()

        output_tokens = self.output_tokens

        scores = self.scores.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "inputTokens": input_tokens,
                "latencyMs": latency_ms,
                "outputTokens": output_tokens,
                "scores": scores,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experiment_summary_scores import ExperimentSummaryScores
        from ..models.latency_summary import LatencySummary

        d = dict(src_dict)
        input_tokens = d.pop("inputTokens")

        latency_ms = LatencySummary.from_dict(d.pop("latencyMs"))

        output_tokens = d.pop("outputTokens")

        scores = ExperimentSummaryScores.from_dict(d.pop("scores"))

        experiment_summary = cls(
            input_tokens=input_tokens,
            latency_ms=latency_ms,
            output_tokens=output_tokens,
            scores=scores,
        )

        return experiment_summary
