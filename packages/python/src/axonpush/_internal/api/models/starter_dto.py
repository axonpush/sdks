from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.starter_dto_destination_type import StarterDTODestinationType
from ..models.starter_dto_key import StarterDTOKey
from ..types import UNSET, Unset

T = TypeVar("T", bound="StarterDTO")


@_attrs_define
class StarterDTO:
    """
    Attributes:
        description (str):
        destination (str): owner means the organisation owner's current email address
        destination_type (StarterDTODestinationType):
        enabled (bool):
        key (StarterDTOKey):
        name (str):
        alert_rule_id (str | Unset): The alert rule behind it; absent while it was never turned on
    """

    description: str
    destination: str
    destination_type: StarterDTODestinationType
    enabled: bool
    key: StarterDTOKey
    name: str
    alert_rule_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        destination = self.destination

        destination_type = self.destination_type.value

        enabled = self.enabled

        key = self.key.value

        name = self.name

        alert_rule_id = self.alert_rule_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "destination": destination,
                "destinationType": destination_type,
                "enabled": enabled,
                "key": key,
                "name": name,
            }
        )
        if alert_rule_id is not UNSET:
            field_dict["alertRuleId"] = alert_rule_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        destination = d.pop("destination")

        destination_type = StarterDTODestinationType(d.pop("destinationType"))

        enabled = d.pop("enabled")

        key = StarterDTOKey(d.pop("key"))

        name = d.pop("name")

        alert_rule_id = d.pop("alertRuleId", UNSET)

        starter_dto = cls(
            description=description,
            destination=destination,
            destination_type=destination_type,
            enabled=enabled,
            key=key,
            name=name,
            alert_rule_id=alert_rule_id,
        )

        return starter_dto
