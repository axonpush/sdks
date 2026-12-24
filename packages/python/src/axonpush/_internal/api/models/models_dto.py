from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_stats_dto import ModelStatsDTO


T = TypeVar("T", bound="ModelsDTO")


@_attrs_define
class ModelsDTO:
    """
    Attributes:
        bucket_ms (int):
        cache_hit_rate (float): Across every model, 0..1
        calls (int): Model calls behind the totals
        cost_usd (float | None): Cost of the priced calls; null when no call has a known price
        models (list[ModelStatsDTO] | None):
        starts (list[str] | None): Bucket starts shared by every model's cost series
        unpriced_calls (int): Calls missing from costUsd because their model has no known price
        unpriced_models (list[str] | None): Models with calls missing from costUsd
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    bucket_ms: int
    cache_hit_rate: float
    calls: int
    cost_usd: float | None
    models: list[ModelStatsDTO] | None
    starts: list[str] | None
    unpriced_calls: int
    unpriced_models: list[str] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.model_stats_dto import ModelStatsDTO

        bucket_ms = self.bucket_ms

        cache_hit_rate = self.cache_hit_rate

        calls = self.calls

        cost_usd: float | None
        cost_usd = self.cost_usd

        models: list[dict[str, Any]] | None
        if isinstance(self.models, list):
            models = []
            for models_type_0_item_data in self.models:
                models_type_0_item = models_type_0_item_data.to_dict()
                models.append(models_type_0_item)

        else:
            models = self.models

        starts: list[str] | None
        if isinstance(self.starts, list):
            starts = self.starts

        else:
            starts = self.starts

        unpriced_calls = self.unpriced_calls

        unpriced_models: list[str] | None
        if isinstance(self.unpriced_models, list):
            unpriced_models = self.unpriced_models

        else:
            unpriced_models = self.unpriced_models

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucketMs": bucket_ms,
                "cacheHitRate": cache_hit_rate,
                "calls": calls,
                "costUsd": cost_usd,
                "models": models,
                "starts": starts,
                "unpricedCalls": unpriced_calls,
                "unpricedModels": unpriced_models,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_stats_dto import ModelStatsDTO

        d = dict(src_dict)
        bucket_ms = d.pop("bucketMs")

        cache_hit_rate = d.pop("cacheHitRate")

        calls = d.pop("calls")

        def _parse_cost_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cost_usd = _parse_cost_usd(d.pop("costUsd"))

        def _parse_models(data: object) -> list[ModelStatsDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = []
                _models_type_0 = data
                for models_type_0_item_data in _models_type_0:
                    models_type_0_item = ModelStatsDTO.from_dict(
                        models_type_0_item_data
                    )

                    models_type_0.append(models_type_0_item)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ModelStatsDTO] | None, data)

        models = _parse_models(d.pop("models"))

        def _parse_starts(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                starts_type_0 = cast(list[str], data)

                return starts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        starts = _parse_starts(d.pop("starts"))

        unpriced_calls = d.pop("unpricedCalls")

        def _parse_unpriced_models(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unpriced_models_type_0 = cast(list[str], data)

                return unpriced_models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        unpriced_models = _parse_unpriced_models(d.pop("unpricedModels"))

        schema = d.pop("$schema", UNSET)

        models_dto = cls(
            bucket_ms=bucket_ms,
            cache_hit_rate=cache_hit_rate,
            calls=calls,
            cost_usd=cost_usd,
            models=models,
            starts=starts,
            unpriced_calls=unpriced_calls,
            unpriced_models=unpriced_models,
            schema=schema,
        )

        return models_dto
