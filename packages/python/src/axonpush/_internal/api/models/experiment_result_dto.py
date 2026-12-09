from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.experiment_result_dto_status import ExperimentResultDTOStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.result_score import ResultScore


T = TypeVar("T", bound="ExperimentResultDTO")


@_attrs_define
class ExperimentResultDTO:
    """
    Attributes:
        input_tokens (int):
        item_id (str):
        latency_ms (float):
        output_tokens (int):
        scores (list[ResultScore] | None):
        status (ExperimentResultDTOStatus):
        error (str | Unset):
        expected_output (Any | Unset):
        input_ (Any | Unset):
        output (Any | Unset):
    """

    input_tokens: int
    item_id: str
    latency_ms: float
    output_tokens: int
    scores: list[ResultScore] | None
    status: ExperimentResultDTOStatus
    error: str | Unset = UNSET
    expected_output: Any | Unset = UNSET
    input_: Any | Unset = UNSET
    output: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.result_score import ResultScore

        input_tokens = self.input_tokens

        item_id = self.item_id

        latency_ms = self.latency_ms

        output_tokens = self.output_tokens

        scores: list[dict[str, Any]] | None
        if isinstance(self.scores, list):
            scores = []
            for scores_type_0_item_data in self.scores:
                scores_type_0_item = scores_type_0_item_data.to_dict()
                scores.append(scores_type_0_item)

        else:
            scores = self.scores

        status = self.status.value

        error = self.error

        expected_output = self.expected_output

        input_ = self.input_

        output = self.output

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "inputTokens": input_tokens,
                "itemId": item_id,
                "latencyMs": latency_ms,
                "outputTokens": output_tokens,
                "scores": scores,
                "status": status,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if expected_output is not UNSET:
            field_dict["expectedOutput"] = expected_output
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_score import ResultScore

        d = dict(src_dict)
        input_tokens = d.pop("inputTokens")

        item_id = d.pop("itemId")

        latency_ms = d.pop("latencyMs")

        output_tokens = d.pop("outputTokens")

        def _parse_scores(data: object) -> list[ResultScore] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scores_type_0 = []
                _scores_type_0 = data
                for scores_type_0_item_data in _scores_type_0:
                    scores_type_0_item = ResultScore.from_dict(scores_type_0_item_data)

                    scores_type_0.append(scores_type_0_item)

                return scores_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ResultScore] | None, data)

        scores = _parse_scores(d.pop("scores"))

        status = ExperimentResultDTOStatus(d.pop("status"))

        error = d.pop("error", UNSET)

        expected_output = d.pop("expectedOutput", UNSET)

        input_ = d.pop("input", UNSET)

        output = d.pop("output", UNSET)

        experiment_result_dto = cls(
            input_tokens=input_tokens,
            item_id=item_id,
            latency_ms=latency_ms,
            output_tokens=output_tokens,
            scores=scores,
            status=status,
            error=error,
            expected_output=expected_output,
            input_=input_,
            output=output,
        )

        return experiment_result_dto
