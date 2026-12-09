from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tier import Tier


T = TypeVar("T", bound="Price")


@_attrs_define
class Price:
    """
    Attributes:
        model (str):
        cache_read_per_m_tok (float | Unset):
        cache_write_per_m_tok (float | Unset):
        input_per_m_tok (float | Unset):
        mode (str | Unset):
        output_per_m_tok (float | Unset):
        provider (str | Unset):
        tiers (list[Tier] | None | Unset):
    """

    model: str
    cache_read_per_m_tok: float | Unset = UNSET
    cache_write_per_m_tok: float | Unset = UNSET
    input_per_m_tok: float | Unset = UNSET
    mode: str | Unset = UNSET
    output_per_m_tok: float | Unset = UNSET
    provider: str | Unset = UNSET
    tiers: list[Tier] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.tier import Tier

        model = self.model

        cache_read_per_m_tok = self.cache_read_per_m_tok

        cache_write_per_m_tok = self.cache_write_per_m_tok

        input_per_m_tok = self.input_per_m_tok

        mode = self.mode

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
                "model": model,
            }
        )
        if cache_read_per_m_tok is not UNSET:
            field_dict["cacheReadPerMTok"] = cache_read_per_m_tok
        if cache_write_per_m_tok is not UNSET:
            field_dict["cacheWritePerMTok"] = cache_write_per_m_tok
        if input_per_m_tok is not UNSET:
            field_dict["inputPerMTok"] = input_per_m_tok
        if mode is not UNSET:
            field_dict["mode"] = mode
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
        model = d.pop("model")

        cache_read_per_m_tok = d.pop("cacheReadPerMTok", UNSET)

        cache_write_per_m_tok = d.pop("cacheWritePerMTok", UNSET)

        input_per_m_tok = d.pop("inputPerMTok", UNSET)

        mode = d.pop("mode", UNSET)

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

        price = cls(
            model=model,
            cache_read_per_m_tok=cache_read_per_m_tok,
            cache_write_per_m_tok=cache_write_per_m_tok,
            input_per_m_tok=input_per_m_tok,
            mode=mode,
            output_per_m_tok=output_per_m_tok,
            provider=provider,
            tiers=tiers,
        )

        return price
