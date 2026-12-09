from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.spend_reason_dto_reason import SpendReasonDTOReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="SpendReasonDTO")


@_attrs_define
class SpendReasonDTO:
    """
    Attributes:
        calls (int):
        cost_usd (float):
        reason (SpendReasonDTOReason):
        tokens (int):
    """

    calls: int
    cost_usd: float
    reason: SpendReasonDTOReason
    tokens: int

    def to_dict(self) -> dict[str, Any]:
        calls = self.calls

        cost_usd = self.cost_usd

        reason = self.reason.value

        tokens = self.tokens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calls": calls,
                "costUsd": cost_usd,
                "reason": reason,
                "tokens": tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        calls = d.pop("calls")

        cost_usd = d.pop("costUsd")

        reason = SpendReasonDTOReason(d.pop("reason"))

        tokens = d.pop("tokens")

        spend_reason_dto = cls(
            calls=calls,
            cost_usd=cost_usd,
            reason=reason,
            tokens=tokens,
        )

        return spend_reason_dto
