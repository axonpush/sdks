from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ingest_rule_preset_dto import IngestRulePresetDTO


T = TypeVar("T", bound="PresetsOutputBody")


@_attrs_define
class PresetsOutputBody:
    """
    Attributes:
        hours (int): Hours of stored telemetry the estimates cover
        presets (list[IngestRulePresetDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    hours: int
    presets: list[IngestRulePresetDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.ingest_rule_preset_dto import IngestRulePresetDTO

        hours = self.hours

        presets: list[dict[str, Any]] | None
        if isinstance(self.presets, list):
            presets = []
            for presets_type_0_item_data in self.presets:
                presets_type_0_item = presets_type_0_item_data.to_dict()
                presets.append(presets_type_0_item)

        else:
            presets = self.presets

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hours": hours,
                "presets": presets,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ingest_rule_preset_dto import IngestRulePresetDTO

        d = dict(src_dict)
        hours = d.pop("hours")

        def _parse_presets(data: object) -> list[IngestRulePresetDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                presets_type_0 = []
                _presets_type_0 = data
                for presets_type_0_item_data in _presets_type_0:
                    presets_type_0_item = IngestRulePresetDTO.from_dict(
                        presets_type_0_item_data
                    )

                    presets_type_0.append(presets_type_0_item)

                return presets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IngestRulePresetDTO] | None, data)

        presets = _parse_presets(d.pop("presets"))

        schema = d.pop("$schema", UNSET)

        presets_output_body = cls(
            hours=hours,
            presets=presets,
            schema=schema,
        )

        return presets_output_body
