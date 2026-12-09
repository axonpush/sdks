from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.topic_run_dto_method import TopicRunDTOMethod
from ..models.topic_run_dto_source import TopicRunDTOSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="TopicRunDTO")


@_attrs_define
class TopicRunDTO:
    """
    Attributes:
        created_at (datetime.datetime):
        doc_count (int):
        method (TopicRunDTOMethod):
        run_id (str):
        source (TopicRunDTOSource):
        window_end (datetime.datetime):
        window_start (datetime.datetime):
        fallback_reason (str | Unset): Why embeddings were configured but not used
        model (str | Unset):
    """

    created_at: datetime.datetime
    doc_count: int
    method: TopicRunDTOMethod
    run_id: str
    source: TopicRunDTOSource
    window_end: datetime.datetime
    window_start: datetime.datetime
    fallback_reason: str | Unset = UNSET
    model: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        doc_count = self.doc_count

        method = self.method.value

        run_id = self.run_id

        source = self.source.value

        window_end = self.window_end.isoformat()

        window_start = self.window_start.isoformat()

        fallback_reason = self.fallback_reason

        model = self.model

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "docCount": doc_count,
                "method": method,
                "runId": run_id,
                "source": source,
                "windowEnd": window_end,
                "windowStart": window_start,
            }
        )
        if fallback_reason is not UNSET:
            field_dict["fallbackReason"] = fallback_reason
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = isoparse(d.pop("createdAt"))

        doc_count = d.pop("docCount")

        method = TopicRunDTOMethod(d.pop("method"))

        run_id = d.pop("runId")

        source = TopicRunDTOSource(d.pop("source"))

        window_end = isoparse(d.pop("windowEnd"))

        window_start = isoparse(d.pop("windowStart"))

        fallback_reason = d.pop("fallbackReason", UNSET)

        model = d.pop("model", UNSET)

        topic_run_dto = cls(
            created_at=created_at,
            doc_count=doc_count,
            method=method,
            run_id=run_id,
            source=source,
            window_end=window_end,
            window_start=window_start,
            fallback_reason=fallback_reason,
            model=model,
        )

        return topic_run_dto
