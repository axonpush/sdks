from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProvenanceEntry")


@_attrs_define
class ProvenanceEntry:
    """
    Attributes:
        model_calls (int):
        models (list[str] | None):
        name (str):
        provider (str):
        records (int): Records holding at least one output from this provider
        restricted (bool): The provider's terms bar training competing models on its outputs
        terms (str | Unset):
        terms_url (str | Unset):
    """

    model_calls: int
    models: list[str] | None
    name: str
    provider: str
    records: int
    restricted: bool
    terms: str | Unset = UNSET
    terms_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        model_calls = self.model_calls

        models: list[str] | None
        if isinstance(self.models, list):
            models = self.models

        else:
            models = self.models

        name = self.name

        provider = self.provider

        records = self.records

        restricted = self.restricted

        terms = self.terms

        terms_url = self.terms_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "modelCalls": model_calls,
                "models": models,
                "name": name,
                "provider": provider,
                "records": records,
                "restricted": restricted,
            }
        )
        if terms is not UNSET:
            field_dict["terms"] = terms
        if terms_url is not UNSET:
            field_dict["termsUrl"] = terms_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        model_calls = d.pop("modelCalls")

        def _parse_models(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = cast(list[str], data)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        models = _parse_models(d.pop("models"))

        name = d.pop("name")

        provider = d.pop("provider")

        records = d.pop("records")

        restricted = d.pop("restricted")

        terms = d.pop("terms", UNSET)

        terms_url = d.pop("termsUrl", UNSET)

        provenance_entry = cls(
            model_calls=model_calls,
            models=models,
            name=name,
            provider=provider,
            records=records,
            restricted=restricted,
            terms=terms,
            terms_url=terms_url,
        )

        return provenance_entry
