from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.review_input_body_outcome import ReviewInputBodyOutcome
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_score import ReviewScore


T = TypeVar("T", bound="ReviewInputBody")


@_attrs_define
class ReviewInputBody:
    """
    Attributes:
        outcome (ReviewInputBodyOutcome):
        schema (str | Unset): A URL to the JSON Schema for this object.
        scores (list[ReviewScore] | None | Unset):
    """

    outcome: ReviewInputBodyOutcome
    schema: str | Unset = UNSET
    scores: list[ReviewScore] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.review_score import ReviewScore

        outcome = self.outcome.value

        schema = self.schema

        scores: list[dict[str, Any]] | None | Unset
        if isinstance(self.scores, Unset):
            scores = UNSET
        elif isinstance(self.scores, list):
            scores = []
            for scores_type_0_item_data in self.scores:
                scores_type_0_item = scores_type_0_item_data.to_dict()
                scores.append(scores_type_0_item)

        else:
            scores = self.scores

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "outcome": outcome,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if scores is not UNSET:
            field_dict["scores"] = scores

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_score import ReviewScore

        d = dict(src_dict)
        outcome = ReviewInputBodyOutcome(d.pop("outcome"))

        schema = d.pop("$schema", UNSET)

        def _parse_scores(data: object) -> list[ReviewScore] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scores_type_0 = []
                _scores_type_0 = data
                for scores_type_0_item_data in _scores_type_0:
                    scores_type_0_item = ReviewScore.from_dict(scores_type_0_item_data)

                    scores_type_0.append(scores_type_0_item)

                return scores_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReviewScore] | None | Unset, data)

        scores = _parse_scores(d.pop("scores", UNSET))

        review_input_body = cls(
            outcome=outcome,
            schema=schema,
            scores=scores,
        )

        return review_input_body
