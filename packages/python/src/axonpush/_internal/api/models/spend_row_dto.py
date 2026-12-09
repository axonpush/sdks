from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SpendRowDTO")


@_attrs_define
class SpendRowDTO:
    """
    Attributes:
        calls (int):
        cost_usd (float):
        key (str):
        tokens (int):
        wasted_calls (int):
        wasted_cost_usd (float):
        wasted_tokens (int):
    """

    calls: int
    cost_usd: float
    key: str
    tokens: int
    wasted_calls: int
    wasted_cost_usd: float
    wasted_tokens: int

    def to_dict(self) -> dict[str, Any]:
        calls = self.calls

        cost_usd = self.cost_usd

        key = self.key

        tokens = self.tokens

        wasted_calls = self.wasted_calls

        wasted_cost_usd = self.wasted_cost_usd

        wasted_tokens = self.wasted_tokens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calls": calls,
                "costUsd": cost_usd,
                "key": key,
                "tokens": tokens,
                "wastedCalls": wasted_calls,
                "wastedCostUsd": wasted_cost_usd,
                "wastedTokens": wasted_tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        calls = d.pop("calls")

        cost_usd = d.pop("costUsd")

        key = d.pop("key")

        tokens = d.pop("tokens")

        wasted_calls = d.pop("wastedCalls")

        wasted_cost_usd = d.pop("wastedCostUsd")

        wasted_tokens = d.pop("wastedTokens")

        spend_row_dto = cls(
            calls=calls,
            cost_usd=cost_usd,
            key=key,
            tokens=tokens,
            wasted_calls=wasted_calls,
            wasted_cost_usd=wasted_cost_usd,
            wasted_tokens=wasted_tokens,
        )

        return spend_row_dto
