from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provenance_entry import ProvenanceEntry


T = TypeVar("T", bound="Provenance")


@_attrs_define
class Provenance:
    """
    Attributes:
        providers (list[ProvenanceEntry] | None):
        restricted_records (int): Records holding output from a restricted provider
    """

    providers: list[ProvenanceEntry] | None
    restricted_records: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.provenance_entry import ProvenanceEntry

        providers: list[dict[str, Any]] | None
        if isinstance(self.providers, list):
            providers = []
            for providers_type_0_item_data in self.providers:
                providers_type_0_item = providers_type_0_item_data.to_dict()
                providers.append(providers_type_0_item)

        else:
            providers = self.providers

        restricted_records = self.restricted_records

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "providers": providers,
                "restrictedRecords": restricted_records,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provenance_entry import ProvenanceEntry

        d = dict(src_dict)

        def _parse_providers(data: object) -> list[ProvenanceEntry] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                providers_type_0 = []
                _providers_type_0 = data
                for providers_type_0_item_data in _providers_type_0:
                    providers_type_0_item = ProvenanceEntry.from_dict(
                        providers_type_0_item_data
                    )

                    providers_type_0.append(providers_type_0_item)

                return providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProvenanceEntry] | None, data)

        providers = _parse_providers(d.pop("providers"))

        restricted_records = d.pop("restrictedRecords")

        provenance = cls(
            providers=providers,
            restricted_records=restricted_records,
        )

        return provenance
