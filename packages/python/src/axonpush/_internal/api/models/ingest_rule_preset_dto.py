from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ingest_rule_preset_dto_id import IngestRulePresetDTOId
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.preset_estimate import PresetEstimate


T = TypeVar("T", bound="IngestRulePresetDTO")


@_attrs_define
class IngestRulePresetDTO:
    """
    Attributes:
        description (str):
        enabled (bool): True when an enabled rule of this app uses the preset
        estimate (PresetEstimate):
        id (IngestRulePresetDTOId): Create a rule with match.preset set to this to turn the preset on
        name (str):
        rule_id (str | Unset): The app's rule that uses the preset, if there is one
    """

    description: str
    enabled: bool
    estimate: PresetEstimate
    id: IngestRulePresetDTOId
    name: str
    rule_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.preset_estimate import PresetEstimate

        description = self.description

        enabled = self.enabled

        estimate = self.estimate.to_dict()

        id = self.id.value

        name = self.name

        rule_id = self.rule_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "enabled": enabled,
                "estimate": estimate,
                "id": id,
                "name": name,
            }
        )
        if rule_id is not UNSET:
            field_dict["ruleId"] = rule_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preset_estimate import PresetEstimate

        d = dict(src_dict)
        description = d.pop("description")

        enabled = d.pop("enabled")

        estimate = PresetEstimate.from_dict(d.pop("estimate"))

        id = IngestRulePresetDTOId(d.pop("id"))

        name = d.pop("name")

        rule_id = d.pop("ruleId", UNSET)

        ingest_rule_preset_dto = cls(
            description=description,
            enabled=enabled,
            estimate=estimate,
            id=id,
            name=name,
            rule_id=rule_id,
        )

        return ingest_rule_preset_dto
