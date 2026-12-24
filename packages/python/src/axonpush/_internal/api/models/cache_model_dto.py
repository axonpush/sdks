from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CacheModelDTO")


@_attrs_define
class CacheModelDTO:
    """
    Attributes:
        cache_read_tokens (int):
        cache_write_tokens (int):
        cached_calls (int):
        calls (int):
        cost_usd (float):
        hit_ratio (float): Share of prompt tokens read from cache (0-1)
        input_tokens (int):
        model (str):
        provider (str):
        uncosted_calls (int): Calls that used tokens but have no known price; their cost is unknown, not zero
        reuse_ratio (float | Unset): Cache reads per cache write token; absent when nothing was written
        savings_usd (float | Unset): What cache reads saved against full input price; absent when the price is unknown
    """

    cache_read_tokens: int
    cache_write_tokens: int
    cached_calls: int
    calls: int
    cost_usd: float
    hit_ratio: float
    input_tokens: int
    model: str
    provider: str
    uncosted_calls: int
    reuse_ratio: float | Unset = UNSET
    savings_usd: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cache_read_tokens = self.cache_read_tokens

        cache_write_tokens = self.cache_write_tokens

        cached_calls = self.cached_calls

        calls = self.calls

        cost_usd = self.cost_usd

        hit_ratio = self.hit_ratio

        input_tokens = self.input_tokens

        model = self.model

        provider = self.provider

        uncosted_calls = self.uncosted_calls

        reuse_ratio = self.reuse_ratio

        savings_usd = self.savings_usd

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cacheReadTokens": cache_read_tokens,
                "cacheWriteTokens": cache_write_tokens,
                "cachedCalls": cached_calls,
                "calls": calls,
                "costUsd": cost_usd,
                "hitRatio": hit_ratio,
                "inputTokens": input_tokens,
                "model": model,
                "provider": provider,
                "uncostedCalls": uncosted_calls,
            }
        )
        if reuse_ratio is not UNSET:
            field_dict["reuseRatio"] = reuse_ratio
        if savings_usd is not UNSET:
            field_dict["savingsUsd"] = savings_usd

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cache_read_tokens = d.pop("cacheReadTokens")

        cache_write_tokens = d.pop("cacheWriteTokens")

        cached_calls = d.pop("cachedCalls")

        calls = d.pop("calls")

        cost_usd = d.pop("costUsd")

        hit_ratio = d.pop("hitRatio")

        input_tokens = d.pop("inputTokens")

        model = d.pop("model")

        provider = d.pop("provider")

        uncosted_calls = d.pop("uncostedCalls")

        reuse_ratio = d.pop("reuseRatio", UNSET)

        savings_usd = d.pop("savingsUsd", UNSET)

        cache_model_dto = cls(
            cache_read_tokens=cache_read_tokens,
            cache_write_tokens=cache_write_tokens,
            cached_calls=cached_calls,
            calls=calls,
            cost_usd=cost_usd,
            hit_ratio=hit_ratio,
            input_tokens=input_tokens,
            model=model,
            provider=provider,
            uncosted_calls=uncosted_calls,
            reuse_ratio=reuse_ratio,
            savings_usd=savings_usd,
        )

        return cache_model_dto
