from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelStatsDTO")


@_attrs_define
class ModelStatsDTO:
    """
    Attributes:
        cache_hit_rate (float): 0..1
        cache_read_tokens (int):
        cache_write_tokens (int):
        calls (int):
        cost (list[float] | None): Cost per bucket, oldest first
        cost_usd (float):
        input_tokens (int):
        model (str):
        output_tokens (int):
        provider (str | Unset):
    """

    cache_hit_rate: float
    cache_read_tokens: int
    cache_write_tokens: int
    calls: int
    cost: list[float] | None
    cost_usd: float
    input_tokens: int
    model: str
    output_tokens: int
    provider: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cache_hit_rate = self.cache_hit_rate

        cache_read_tokens = self.cache_read_tokens

        cache_write_tokens = self.cache_write_tokens

        calls = self.calls

        cost: list[float] | None
        if isinstance(self.cost, list):
            cost = self.cost

        else:
            cost = self.cost

        cost_usd = self.cost_usd

        input_tokens = self.input_tokens

        model = self.model

        output_tokens = self.output_tokens

        provider = self.provider

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cacheHitRate": cache_hit_rate,
                "cacheReadTokens": cache_read_tokens,
                "cacheWriteTokens": cache_write_tokens,
                "calls": calls,
                "cost": cost,
                "costUsd": cost_usd,
                "inputTokens": input_tokens,
                "model": model,
                "outputTokens": output_tokens,
            }
        )
        if provider is not UNSET:
            field_dict["provider"] = provider

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cache_hit_rate = d.pop("cacheHitRate")

        cache_read_tokens = d.pop("cacheReadTokens")

        cache_write_tokens = d.pop("cacheWriteTokens")

        calls = d.pop("calls")

        def _parse_cost(data: object) -> list[float] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cost_type_0 = cast(list[float], data)

                return cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None, data)

        cost = _parse_cost(d.pop("cost"))

        cost_usd = d.pop("costUsd")

        input_tokens = d.pop("inputTokens")

        model = d.pop("model")

        output_tokens = d.pop("outputTokens")

        provider = d.pop("provider", UNSET)

        model_stats_dto = cls(
            cache_hit_rate=cache_hit_rate,
            cache_read_tokens=cache_read_tokens,
            cache_write_tokens=cache_write_tokens,
            calls=calls,
            cost=cost,
            cost_usd=cost_usd,
            input_tokens=input_tokens,
            model=model,
            output_tokens=output_tokens,
            provider=provider,
        )

        return model_stats_dto
