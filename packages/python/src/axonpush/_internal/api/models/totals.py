from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Totals")


@_attrs_define
class Totals:
    """
    Attributes:
        conversations (int):
        failed (int):
        failure_rate (float): failed / runs, 0..1
        input_tokens (int):
        output_tokens (int):
        p_50_ms (float):
        p_95_ms (float):
        rejected (int):
        runs (int):
        spend_usd (float | None): Null when no call reported or priced a cost
        succeeded (int):
        success_rate (float): succeeded / runs, 0..1
        tokens (int):
    """

    conversations: int
    failed: int
    failure_rate: float
    input_tokens: int
    output_tokens: int
    p_50_ms: float
    p_95_ms: float
    rejected: int
    runs: int
    spend_usd: float | None
    succeeded: int
    success_rate: float
    tokens: int

    def to_dict(self) -> dict[str, Any]:
        conversations = self.conversations

        failed = self.failed

        failure_rate = self.failure_rate

        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        p_50_ms = self.p_50_ms

        p_95_ms = self.p_95_ms

        rejected = self.rejected

        runs = self.runs

        spend_usd: float | None
        spend_usd = self.spend_usd

        succeeded = self.succeeded

        success_rate = self.success_rate

        tokens = self.tokens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "conversations": conversations,
                "failed": failed,
                "failureRate": failure_rate,
                "inputTokens": input_tokens,
                "outputTokens": output_tokens,
                "p50Ms": p_50_ms,
                "p95Ms": p_95_ms,
                "rejected": rejected,
                "runs": runs,
                "spendUsd": spend_usd,
                "succeeded": succeeded,
                "successRate": success_rate,
                "tokens": tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        conversations = d.pop("conversations")

        failed = d.pop("failed")

        failure_rate = d.pop("failureRate")

        input_tokens = d.pop("inputTokens")

        output_tokens = d.pop("outputTokens")

        p_50_ms = d.pop("p50Ms")

        p_95_ms = d.pop("p95Ms")

        rejected = d.pop("rejected")

        runs = d.pop("runs")

        def _parse_spend_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        spend_usd = _parse_spend_usd(d.pop("spendUsd"))

        succeeded = d.pop("succeeded")

        success_rate = d.pop("successRate")

        tokens = d.pop("tokens")

        totals = cls(
            conversations=conversations,
            failed=failed,
            failure_rate=failure_rate,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            rejected=rejected,
            runs=runs,
            spend_usd=spend_usd,
            succeeded=succeeded,
            success_rate=success_rate,
            tokens=tokens,
        )

        return totals
