from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delta import Delta


T = TypeVar("T", bound="Deltas")


@_attrs_define
class Deltas:
    """
    Attributes:
        conversations (Delta):
        failure_rate (Delta):
        p_50_ms (Delta):
        p_95_ms (Delta):
        runs (Delta):
        spend_usd (Delta):
        success_rate (Delta):
        tokens (Delta):
    """

    conversations: Delta
    failure_rate: Delta
    p_50_ms: Delta
    p_95_ms: Delta
    runs: Delta
    spend_usd: Delta
    success_rate: Delta
    tokens: Delta

    def to_dict(self) -> dict[str, Any]:
        from ..models.delta import Delta

        conversations = self.conversations.to_dict()

        failure_rate = self.failure_rate.to_dict()

        p_50_ms = self.p_50_ms.to_dict()

        p_95_ms = self.p_95_ms.to_dict()

        runs = self.runs.to_dict()

        spend_usd = self.spend_usd.to_dict()

        success_rate = self.success_rate.to_dict()

        tokens = self.tokens.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "conversations": conversations,
                "failureRate": failure_rate,
                "p50Ms": p_50_ms,
                "p95Ms": p_95_ms,
                "runs": runs,
                "spendUsd": spend_usd,
                "successRate": success_rate,
                "tokens": tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delta import Delta

        d = dict(src_dict)
        conversations = Delta.from_dict(d.pop("conversations"))

        failure_rate = Delta.from_dict(d.pop("failureRate"))

        p_50_ms = Delta.from_dict(d.pop("p50Ms"))

        p_95_ms = Delta.from_dict(d.pop("p95Ms"))

        runs = Delta.from_dict(d.pop("runs"))

        spend_usd = Delta.from_dict(d.pop("spendUsd"))

        success_rate = Delta.from_dict(d.pop("successRate"))

        tokens = Delta.from_dict(d.pop("tokens"))

        deltas = cls(
            conversations=conversations,
            failure_rate=failure_rate,
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            runs=runs,
            spend_usd=spend_usd,
            success_rate=success_rate,
            tokens=tokens,
        )

        return deltas
