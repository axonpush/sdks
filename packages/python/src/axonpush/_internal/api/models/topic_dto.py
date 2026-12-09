from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TopicDTO")


@_attrs_define
class TopicDTO:
    """
    Attributes:
        cost_usd (float):
        failed_count (int):
        is_new (bool):
        is_outlier (bool):
        keywords (list[str] | None):
        label (str):
        p_50_duration_ms (float):
        refused_count (int):
        share (float): Share of the run's asks or failures (0-1)
        size (int):
        tokens (int):
        topic_id (str):
        trace_ids (list[str] | None):
    """

    cost_usd: float
    failed_count: int
    is_new: bool
    is_outlier: bool
    keywords: list[str] | None
    label: str
    p_50_duration_ms: float
    refused_count: int
    share: float
    size: int
    tokens: int
    topic_id: str
    trace_ids: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        cost_usd = self.cost_usd

        failed_count = self.failed_count

        is_new = self.is_new

        is_outlier = self.is_outlier

        keywords: list[str] | None
        if isinstance(self.keywords, list):
            keywords = self.keywords

        else:
            keywords = self.keywords

        label = self.label

        p_50_duration_ms = self.p_50_duration_ms

        refused_count = self.refused_count

        share = self.share

        size = self.size

        tokens = self.tokens

        topic_id = self.topic_id

        trace_ids: list[str] | None
        if isinstance(self.trace_ids, list):
            trace_ids = self.trace_ids

        else:
            trace_ids = self.trace_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costUsd": cost_usd,
                "failedCount": failed_count,
                "isNew": is_new,
                "isOutlier": is_outlier,
                "keywords": keywords,
                "label": label,
                "p50DurationMs": p_50_duration_ms,
                "refusedCount": refused_count,
                "share": share,
                "size": size,
                "tokens": tokens,
                "topicId": topic_id,
                "traceIds": trace_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cost_usd = d.pop("costUsd")

        failed_count = d.pop("failedCount")

        is_new = d.pop("isNew")

        is_outlier = d.pop("isOutlier")

        def _parse_keywords(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                keywords_type_0 = cast(list[str], data)

                return keywords_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        keywords = _parse_keywords(d.pop("keywords"))

        label = d.pop("label")

        p_50_duration_ms = d.pop("p50DurationMs")

        refused_count = d.pop("refusedCount")

        share = d.pop("share")

        size = d.pop("size")

        tokens = d.pop("tokens")

        topic_id = d.pop("topicId")

        def _parse_trace_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                trace_ids_type_0 = cast(list[str], data)

                return trace_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        trace_ids = _parse_trace_ids(d.pop("traceIds"))

        topic_dto = cls(
            cost_usd=cost_usd,
            failed_count=failed_count,
            is_new=is_new,
            is_outlier=is_outlier,
            keywords=keywords,
            label=label,
            p_50_duration_ms=p_50_duration_ms,
            refused_count=refused_count,
            share=share,
            size=size,
            tokens=tokens,
            topic_id=topic_id,
            trace_ids=trace_ids,
        )

        return topic_dto
