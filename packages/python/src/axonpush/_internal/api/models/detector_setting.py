from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.detector_setting_action import DetectorSettingAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="DetectorSetting")


@_attrs_define
class DetectorSetting:
    """
    Attributes:
        action (DetectorSettingAction):
        description (str):
        example (str):
        label (str):
        name (str):
    """

    action: DetectorSettingAction
    description: str
    example: str
    label: str
    name: str

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        description = self.description

        example = self.example

        label = self.label

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "description": description,
                "example": example,
                "label": label,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = DetectorSettingAction(d.pop("action"))

        description = d.pop("description")

        example = d.pop("example")

        label = d.pop("label")

        name = d.pop("name")

        detector_setting = cls(
            action=action,
            description=description,
            example=example,
            label=label,
            name=name,
        )

        return detector_setting
