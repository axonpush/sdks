from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.panel_threshold_color import PanelThresholdColor
from ..types import UNSET, Unset

T = TypeVar("T", bound="PanelThreshold")


@_attrs_define
class PanelThreshold:
    """
    Attributes:
        color (PanelThresholdColor):
        value (float):
    """

    color: PanelThresholdColor
    value: float

    def to_dict(self) -> dict[str, Any]:
        color = self.color.value

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "color": color,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        color = PanelThresholdColor(d.pop("color"))

        value = d.pop("value")

        panel_threshold = cls(
            color=color,
            value=value,
        )

        return panel_threshold
