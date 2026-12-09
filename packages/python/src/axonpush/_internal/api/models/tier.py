from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Tier")


@_attrs_define
class Tier:
    """
    Attributes:
        above_tokens (int):
        cache_read_per_m_tok (float | Unset):
        cache_write_per_m_tok (float | Unset):
        input_per_m_tok (float | Unset):
        output_per_m_tok (float | Unset):
    """

    above_tokens: int
    cache_read_per_m_tok: float | Unset = UNSET
    cache_write_per_m_tok: float | Unset = UNSET
    input_per_m_tok: float | Unset = UNSET
    output_per_m_tok: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        above_tokens = self.above_tokens

        cache_read_per_m_tok = self.cache_read_per_m_tok

        cache_write_per_m_tok = self.cache_write_per_m_tok

        input_per_m_tok = self.input_per_m_tok

        output_per_m_tok = self.output_per_m_tok

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "aboveTokens": above_tokens,
            }
        )
        if cache_read_per_m_tok is not UNSET:
            field_dict["cacheReadPerMTok"] = cache_read_per_m_tok
        if cache_write_per_m_tok is not UNSET:
            field_dict["cacheWritePerMTok"] = cache_write_per_m_tok
        if input_per_m_tok is not UNSET:
            field_dict["inputPerMTok"] = input_per_m_tok
        if output_per_m_tok is not UNSET:
            field_dict["outputPerMTok"] = output_per_m_tok

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        above_tokens = d.pop("aboveTokens")

        cache_read_per_m_tok = d.pop("cacheReadPerMTok", UNSET)

        cache_write_per_m_tok = d.pop("cacheWritePerMTok", UNSET)

        input_per_m_tok = d.pop("inputPerMTok", UNSET)

        output_per_m_tok = d.pop("outputPerMTok", UNSET)

        tier = cls(
            above_tokens=above_tokens,
            cache_read_per_m_tok=cache_read_per_m_tok,
            cache_write_per_m_tok=cache_write_per_m_tok,
            input_per_m_tok=input_per_m_tok,
            output_per_m_tok=output_per_m_tok,
        )

        return tier
