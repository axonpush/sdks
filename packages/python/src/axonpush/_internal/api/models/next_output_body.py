from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.queue_item_dto import QueueItemDTO
    from ..models.queue_progress import QueueProgress
    from ..models.score_dto import ScoreDTO


T = TypeVar("T", bound="NextOutputBody")


@_attrs_define
class NextOutputBody:
    """
    Attributes:
        prior_scores (list[ScoreDTO] | None):
        progress (QueueProgress):
        schema (str | Unset): A URL to the JSON Schema for this object.
        item (QueueItemDTO | Unset):
    """

    prior_scores: list[ScoreDTO] | None
    progress: QueueProgress
    schema: str | Unset = UNSET
    item: QueueItemDTO | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.queue_item_dto import QueueItemDTO
        from ..models.queue_progress import QueueProgress
        from ..models.score_dto import ScoreDTO

        prior_scores: list[dict[str, Any]] | None
        if isinstance(self.prior_scores, list):
            prior_scores = []
            for prior_scores_type_0_item_data in self.prior_scores:
                prior_scores_type_0_item = prior_scores_type_0_item_data.to_dict()
                prior_scores.append(prior_scores_type_0_item)

        else:
            prior_scores = self.prior_scores

        progress = self.progress.to_dict()

        schema = self.schema

        item: dict[str, Any] | Unset = UNSET
        if not isinstance(self.item, Unset):
            item = self.item.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "priorScores": prior_scores,
                "progress": progress,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if item is not UNSET:
            field_dict["item"] = item

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.queue_item_dto import QueueItemDTO
        from ..models.queue_progress import QueueProgress
        from ..models.score_dto import ScoreDTO

        d = dict(src_dict)

        def _parse_prior_scores(data: object) -> list[ScoreDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prior_scores_type_0 = []
                _prior_scores_type_0 = data
                for prior_scores_type_0_item_data in _prior_scores_type_0:
                    prior_scores_type_0_item = ScoreDTO.from_dict(
                        prior_scores_type_0_item_data
                    )

                    prior_scores_type_0.append(prior_scores_type_0_item)

                return prior_scores_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScoreDTO] | None, data)

        prior_scores = _parse_prior_scores(d.pop("priorScores"))

        progress = QueueProgress.from_dict(d.pop("progress"))

        schema = d.pop("$schema", UNSET)

        _item = d.pop("item", UNSET)
        item: QueueItemDTO | Unset
        if isinstance(_item, Unset):
            item = UNSET
        else:
            item = QueueItemDTO.from_dict(_item)

        next_output_body = cls(
            prior_scores=prior_scores,
            progress=progress,
            schema=schema,
            item=item,
        )

        return next_output_body
