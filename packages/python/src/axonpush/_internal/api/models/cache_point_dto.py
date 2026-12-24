from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="CachePointDTO")


@_attrs_define
class CachePointDTO:
    """
    Attributes:
        cache_read_tokens (int):
        calls (int):
        hit_ratio (float):
        input_tokens (int):
        start (datetime.datetime):
    """

    cache_read_tokens: int
    calls: int
    hit_ratio: float
    input_tokens: int
    start: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        cache_read_tokens = self.cache_read_tokens

        calls = self.calls

        hit_ratio = self.hit_ratio

        input_tokens = self.input_tokens

        start = self.start.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cacheReadTokens": cache_read_tokens,
                "calls": calls,
                "hitRatio": hit_ratio,
                "inputTokens": input_tokens,
                "start": start,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cache_read_tokens = d.pop("cacheReadTokens")

        calls = d.pop("calls")

        hit_ratio = d.pop("hitRatio")

        input_tokens = d.pop("inputTokens")

        start = isoparse(d.pop("start"))

        cache_point_dto = cls(
            cache_read_tokens=cache_read_tokens,
            calls=calls,
            hit_ratio=hit_ratio,
            input_tokens=input_tokens,
            start=start,
        )

        return cache_point_dto
