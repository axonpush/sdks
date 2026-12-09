from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.score_dto import ScoreDTO


T = TypeVar("T", bound="TraceScoresOutputBody")


@_attrs_define
class TraceScoresOutputBody:
    """
    Attributes:
        scores (list[ScoreDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    scores: list[ScoreDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.score_dto import ScoreDTO

        scores: list[dict[str, Any]] | None
        if isinstance(self.scores, list):
            scores = []
            for scores_type_0_item_data in self.scores:
                scores_type_0_item = scores_type_0_item_data.to_dict()
                scores.append(scores_type_0_item)

        else:
            scores = self.scores

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "scores": scores,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.score_dto import ScoreDTO

        d = dict(src_dict)

        def _parse_scores(data: object) -> list[ScoreDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scores_type_0 = []
                _scores_type_0 = data
                for scores_type_0_item_data in _scores_type_0:
                    scores_type_0_item = ScoreDTO.from_dict(scores_type_0_item_data)

                    scores_type_0.append(scores_type_0_item)

                return scores_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScoreDTO] | None, data)

        scores = _parse_scores(d.pop("scores"))

        schema = d.pop("$schema", UNSET)

        trace_scores_output_body = cls(
            scores=scores,
            schema=schema,
        )

        return trace_scores_output_body
