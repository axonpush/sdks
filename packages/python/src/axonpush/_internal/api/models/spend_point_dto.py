from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SpendPointDTO")


@_attrs_define
class SpendPointDTO:
    """
    Attributes:
        cost_usd (float):
        start (datetime.datetime):
        tokens (int):
        wasted_cost_usd (float):
        wasted_tokens (int):
    """

    cost_usd: float
    start: datetime.datetime
    tokens: int
    wasted_cost_usd: float
    wasted_tokens: int

    def to_dict(self) -> dict[str, Any]:
        cost_usd = self.cost_usd

        start = self.start.isoformat()

        tokens = self.tokens

        wasted_cost_usd = self.wasted_cost_usd

        wasted_tokens = self.wasted_tokens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costUsd": cost_usd,
                "start": start,
                "tokens": tokens,
                "wastedCostUsd": wasted_cost_usd,
                "wastedTokens": wasted_tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cost_usd = d.pop("costUsd")

        start = isoparse(d.pop("start"))

        tokens = d.pop("tokens")

        wasted_cost_usd = d.pop("wastedCostUsd")

        wasted_tokens = d.pop("wastedTokens")

        spend_point_dto = cls(
            cost_usd=cost_usd,
            start=start,
            tokens=tokens,
            wasted_cost_usd=wasted_cost_usd,
            wasted_tokens=wasted_tokens,
        )

        return spend_point_dto
