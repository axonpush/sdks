from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tier import Tier


T = TypeVar("T", bound="OverrideBody")


@_attrs_define
class OverrideBody:
    """
    Attributes:
        model_pattern (str): A model id, or a prefix ending in * (for example anthropic/claude-*)
        schema (str | Unset): A URL to the JSON Schema for this object.
        cache_read_per_m_tok (float | Unset): USD per million cache read tokens; defaults to the input price
        cache_write_per_m_tok (float | Unset): USD per million cache write tokens; defaults to the input price
        input_per_m_tok (float | Unset): USD per million input tokens
        note (str | Unset):
        output_per_m_tok (float | Unset): USD per million output tokens
        provider (str | Unset): Only price calls from this provider
        tiers (list[Tier] | None | Unset): Rates that apply once the prompt is larger than aboveTokens
    """

    model_pattern: str
    schema: str | Unset = UNSET
    cache_read_per_m_tok: float | Unset = UNSET
    cache_write_per_m_tok: float | Unset = UNSET
    input_per_m_tok: float | Unset = UNSET
    note: str | Unset = UNSET
    output_per_m_tok: float | Unset = UNSET
    provider: str | Unset = UNSET
    tiers: list[Tier] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.tier import Tier

        model_pattern = self.model_pattern

        schema = self.schema

        cache_read_per_m_tok = self.cache_read_per_m_tok

        cache_write_per_m_tok = self.cache_write_per_m_tok

        input_per_m_tok = self.input_per_m_tok

        note = self.note

        output_per_m_tok = self.output_per_m_tok

        provider = self.provider

        tiers: list[dict[str, Any]] | None | Unset
        if isinstance(self.tiers, Unset):
            tiers = UNSET
        elif isinstance(self.tiers, list):
            tiers = []
            for tiers_type_0_item_data in self.tiers:
                tiers_type_0_item = tiers_type_0_item_data.to_dict()
                tiers.append(tiers_type_0_item)

        else:
            tiers = self.tiers

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "modelPattern": model_pattern,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if cache_read_per_m_tok is not UNSET:
            field_dict["cacheReadPerMTok"] = cache_read_per_m_tok
        if cache_write_per_m_tok is not UNSET:
            field_dict["cacheWritePerMTok"] = cache_write_per_m_tok
        if input_per_m_tok is not UNSET:
            field_dict["inputPerMTok"] = input_per_m_tok
        if note is not UNSET:
            field_dict["note"] = note
        if output_per_m_tok is not UNSET:
            field_dict["outputPerMTok"] = output_per_m_tok
        if provider is not UNSET:
            field_dict["provider"] = provider
        if tiers is not UNSET:
            field_dict["tiers"] = tiers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tier import Tier

        d = dict(src_dict)
        model_pattern = d.pop("modelPattern")

        schema = d.pop("$schema", UNSET)

        cache_read_per_m_tok = d.pop("cacheReadPerMTok", UNSET)

        cache_write_per_m_tok = d.pop("cacheWritePerMTok", UNSET)

        input_per_m_tok = d.pop("inputPerMTok", UNSET)

        note = d.pop("note", UNSET)

        output_per_m_tok = d.pop("outputPerMTok", UNSET)

        provider = d.pop("provider", UNSET)

        def _parse_tiers(data: object) -> list[Tier] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tiers_type_0 = []
                _tiers_type_0 = data
                for tiers_type_0_item_data in _tiers_type_0:
                    tiers_type_0_item = Tier.from_dict(tiers_type_0_item_data)

                    tiers_type_0.append(tiers_type_0_item)

                return tiers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Tier] | None | Unset, data)

        tiers = _parse_tiers(d.pop("tiers", UNSET))

        override_body = cls(
            model_pattern=model_pattern,
            schema=schema,
            cache_read_per_m_tok=cache_read_per_m_tok,
            cache_write_per_m_tok=cache_write_per_m_tok,
            input_per_m_tok=input_per_m_tok,
            note=note,
            output_per_m_tok=output_per_m_tok,
            provider=provider,
            tiers=tiers,
        )

        return override_body
