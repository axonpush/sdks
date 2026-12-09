from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.cache_dto_bucket import CacheDTOBucket
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cache_model_dto import CacheModelDTO
    from ..models.cache_point_dto import CachePointDTO


T = TypeVar("T", bound="CacheDTO")


@_attrs_define
class CacheDTO:
    """
    Attributes:
        bucket (CacheDTOBucket):
        cache_read_tokens (int):
        cache_write_tokens (int):
        cached_calls (int):
        calls (int):
        hit_ratio (float):
        input_tokens (int):
        models (list[CacheModelDTO] | None):
        savings_usd (float): Savings over models with a known price
        series (list[CachePointDTO] | None):
        since (datetime.datetime):
        unpriced_models (int): Models with cache reads whose savings could not be priced
        until (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
        reuse_ratio (float | Unset):
    """

    bucket: CacheDTOBucket
    cache_read_tokens: int
    cache_write_tokens: int
    cached_calls: int
    calls: int
    hit_ratio: float
    input_tokens: int
    models: list[CacheModelDTO] | None
    savings_usd: float
    series: list[CachePointDTO] | None
    since: datetime.datetime
    unpriced_models: int
    until: datetime.datetime
    schema: str | Unset = UNSET
    reuse_ratio: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cache_model_dto import CacheModelDTO
        from ..models.cache_point_dto import CachePointDTO

        bucket = self.bucket.value

        cache_read_tokens = self.cache_read_tokens

        cache_write_tokens = self.cache_write_tokens

        cached_calls = self.cached_calls

        calls = self.calls

        hit_ratio = self.hit_ratio

        input_tokens = self.input_tokens

        models: list[dict[str, Any]] | None
        if isinstance(self.models, list):
            models = []
            for models_type_0_item_data in self.models:
                models_type_0_item = models_type_0_item_data.to_dict()
                models.append(models_type_0_item)

        else:
            models = self.models

        savings_usd = self.savings_usd

        series: list[dict[str, Any]] | None
        if isinstance(self.series, list):
            series = []
            for series_type_0_item_data in self.series:
                series_type_0_item = series_type_0_item_data.to_dict()
                series.append(series_type_0_item)

        else:
            series = self.series

        since = self.since.isoformat()

        unpriced_models = self.unpriced_models

        until = self.until.isoformat()

        schema = self.schema

        reuse_ratio = self.reuse_ratio

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucket": bucket,
                "cacheReadTokens": cache_read_tokens,
                "cacheWriteTokens": cache_write_tokens,
                "cachedCalls": cached_calls,
                "calls": calls,
                "hitRatio": hit_ratio,
                "inputTokens": input_tokens,
                "models": models,
                "savingsUsd": savings_usd,
                "series": series,
                "since": since,
                "unpricedModels": unpriced_models,
                "until": until,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if reuse_ratio is not UNSET:
            field_dict["reuseRatio"] = reuse_ratio

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cache_model_dto import CacheModelDTO
        from ..models.cache_point_dto import CachePointDTO

        d = dict(src_dict)
        bucket = CacheDTOBucket(d.pop("bucket"))

        cache_read_tokens = d.pop("cacheReadTokens")

        cache_write_tokens = d.pop("cacheWriteTokens")

        cached_calls = d.pop("cachedCalls")

        calls = d.pop("calls")

        hit_ratio = d.pop("hitRatio")

        input_tokens = d.pop("inputTokens")

        def _parse_models(data: object) -> list[CacheModelDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = []
                _models_type_0 = data
                for models_type_0_item_data in _models_type_0:
                    models_type_0_item = CacheModelDTO.from_dict(
                        models_type_0_item_data
                    )

                    models_type_0.append(models_type_0_item)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CacheModelDTO] | None, data)

        models = _parse_models(d.pop("models"))

        savings_usd = d.pop("savingsUsd")

        def _parse_series(data: object) -> list[CachePointDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in _series_type_0:
                    series_type_0_item = CachePointDTO.from_dict(
                        series_type_0_item_data
                    )

                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CachePointDTO] | None, data)

        series = _parse_series(d.pop("series"))

        since = isoparse(d.pop("since"))

        unpriced_models = d.pop("unpricedModels")

        until = isoparse(d.pop("until"))

        schema = d.pop("$schema", UNSET)

        reuse_ratio = d.pop("reuseRatio", UNSET)

        cache_dto = cls(
            bucket=bucket,
            cache_read_tokens=cache_read_tokens,
            cache_write_tokens=cache_write_tokens,
            cached_calls=cached_calls,
            calls=calls,
            hit_ratio=hit_ratio,
            input_tokens=input_tokens,
            models=models,
            savings_usd=savings_usd,
            series=series,
            since=since,
            unpriced_models=unpriced_models,
            until=until,
            schema=schema,
            reuse_ratio=reuse_ratio,
        )

        return cache_dto
