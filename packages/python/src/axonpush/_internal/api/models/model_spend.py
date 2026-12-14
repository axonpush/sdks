from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelSpend")


@_attrs_define
class ModelSpend:
    """
    Attributes:
        calls (int):
        cost_usd (float):
        input_tokens (int):
        model (str):
        output_tokens (int):
        provider (str | Unset):
    """

    calls: int
    cost_usd: float
    input_tokens: int
    model: str
    output_tokens: int
    provider: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        calls = self.calls

        cost_usd = self.cost_usd

        input_tokens = self.input_tokens

        model = self.model

        output_tokens = self.output_tokens

        provider = self.provider

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calls": calls,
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
        calls = d.pop("calls")

        cost_usd = d.pop("costUsd")

        input_tokens = d.pop("inputTokens")

        model = d.pop("model")

        output_tokens = d.pop("outputTokens")

        provider = d.pop("provider", UNSET)

        model_spend = cls(
            calls=calls,
            cost_usd=cost_usd,
            input_tokens=input_tokens,
            model=model,
            output_tokens=output_tokens,
            provider=provider,
        )

        return model_spend
