from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.resolution_source import ResolutionSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.override import Override
    from ..models.price import Price


T = TypeVar("T", bound="Resolution")


@_attrs_define
class Resolution:
    """
    Attributes:
        candidates (list[str] | None): Registry keys tried, most specific first
        model (str):
        source (ResolutionSource):
        schema (str | Unset): A URL to the JSON Schema for this object.
        cost_usd (float | Unset): Cost of the given usage at the resolved price
        override (Override | Unset):
        price (Price | Unset):
        provider (str | Unset):
        version (str | Unset):
    """

    candidates: list[str] | None
    model: str
    source: ResolutionSource
    schema: str | Unset = UNSET
    cost_usd: float | Unset = UNSET
    override: Override | Unset = UNSET
    price: Price | Unset = UNSET
    provider: str | Unset = UNSET
    version: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.override import Override
        from ..models.price import Price

        candidates: list[str] | None
        if isinstance(self.candidates, list):
            candidates = self.candidates

        else:
            candidates = self.candidates

        model = self.model

        source = self.source.value

        schema = self.schema

        cost_usd = self.cost_usd

        override: dict[str, Any] | Unset = UNSET
        if not isinstance(self.override, Unset):
            override = self.override.to_dict()

        price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price, Unset):
            price = self.price.to_dict()

        provider = self.provider

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "candidates": candidates,
                "model": model,
                "source": source,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if cost_usd is not UNSET:
            field_dict["costUsd"] = cost_usd
        if override is not UNSET:
            field_dict["override"] = override
        if price is not UNSET:
            field_dict["price"] = price
        if provider is not UNSET:
            field_dict["provider"] = provider
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.override import Override
        from ..models.price import Price

        d = dict(src_dict)

        def _parse_candidates(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                candidates_type_0 = cast(list[str], data)

                return candidates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        candidates = _parse_candidates(d.pop("candidates"))

        model = d.pop("model")

        source = ResolutionSource(d.pop("source"))

        schema = d.pop("$schema", UNSET)

        cost_usd = d.pop("costUsd", UNSET)

        _override = d.pop("override", UNSET)
        override: Override | Unset
        if isinstance(_override, Unset):
            override = UNSET
        else:
            override = Override.from_dict(_override)

        _price = d.pop("price", UNSET)
        price: Price | Unset
        if isinstance(_price, Unset):
            price = UNSET
        else:
            price = Price.from_dict(_price)

        provider = d.pop("provider", UNSET)

        version = d.pop("version", UNSET)

        resolution = cls(
            candidates=candidates,
            model=model,
            source=source,
            schema=schema,
            cost_usd=cost_usd,
            override=override,
            price=price,
            provider=provider,
            version=version,
        )

        return resolution
