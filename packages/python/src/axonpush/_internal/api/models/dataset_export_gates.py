from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_score_gate import DatasetExportScoreGate


T = TypeVar("T", bound="DatasetExportGates")


@_attrs_define
class DatasetExportGates:
    """
    Attributes:
        dedupe (bool): Drop records whose content matches one already exported
        exclude_failed (bool):
        exclude_refused (bool):
        human_reviewed_only (bool):
        exclude_providers (list[str] | None | Unset): Leave out records holding output from these model providers, e.g.
            openai, anthropic, google
        min_scores (list[DatasetExportScoreGate] | None | Unset):
    """

    dedupe: bool
    exclude_failed: bool
    exclude_refused: bool
    human_reviewed_only: bool
    exclude_providers: list[str] | None | Unset = UNSET
    min_scores: list[DatasetExportScoreGate] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_score_gate import DatasetExportScoreGate

        dedupe = self.dedupe

        exclude_failed = self.exclude_failed

        exclude_refused = self.exclude_refused

        human_reviewed_only = self.human_reviewed_only

        exclude_providers: list[str] | None | Unset
        if isinstance(self.exclude_providers, Unset):
            exclude_providers = UNSET
        elif isinstance(self.exclude_providers, list):
            exclude_providers = self.exclude_providers

        else:
            exclude_providers = self.exclude_providers

        min_scores: list[dict[str, Any]] | None | Unset
        if isinstance(self.min_scores, Unset):
            min_scores = UNSET
        elif isinstance(self.min_scores, list):
            min_scores = []
            for min_scores_type_0_item_data in self.min_scores:
                min_scores_type_0_item = min_scores_type_0_item_data.to_dict()
                min_scores.append(min_scores_type_0_item)

        else:
            min_scores = self.min_scores

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dedupe": dedupe,
                "excludeFailed": exclude_failed,
                "excludeRefused": exclude_refused,
                "humanReviewedOnly": human_reviewed_only,
            }
        )
        if exclude_providers is not UNSET:
            field_dict["excludeProviders"] = exclude_providers
        if min_scores is not UNSET:
            field_dict["minScores"] = min_scores

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_score_gate import DatasetExportScoreGate

        d = dict(src_dict)
        dedupe = d.pop("dedupe")

        exclude_failed = d.pop("excludeFailed")

        exclude_refused = d.pop("excludeRefused")

        human_reviewed_only = d.pop("humanReviewedOnly")

        def _parse_exclude_providers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exclude_providers_type_0 = cast(list[str], data)

                return exclude_providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        exclude_providers = _parse_exclude_providers(d.pop("excludeProviders", UNSET))

        def _parse_min_scores(
            data: object,
        ) -> list[DatasetExportScoreGate] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                min_scores_type_0 = []
                _min_scores_type_0 = data
                for min_scores_type_0_item_data in _min_scores_type_0:
                    min_scores_type_0_item = DatasetExportScoreGate.from_dict(
                        min_scores_type_0_item_data
                    )

                    min_scores_type_0.append(min_scores_type_0_item)

                return min_scores_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetExportScoreGate] | None | Unset, data)

        min_scores = _parse_min_scores(d.pop("minScores", UNSET))

        dataset_export_gates = cls(
            dedupe=dedupe,
            exclude_failed=exclude_failed,
            exclude_refused=exclude_refused,
            human_reviewed_only=human_reviewed_only,
            exclude_providers=exclude_providers,
            min_scores=min_scores,
        )

        return dataset_export_gates
