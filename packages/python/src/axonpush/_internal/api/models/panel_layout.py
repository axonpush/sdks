from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PanelLayout")


@_attrs_define
class PanelLayout:
    """
    Attributes:
        h (int): Height in rows (a row is about 80px)
        w (int): Width in columns; x + w must be at most 12
        x (int): Column, 0 to 11
        y (int): Row
    """

    h: int
    w: int
    x: int
    y: int

    def to_dict(self) -> dict[str, Any]:
        h = self.h

        w = self.w

        x = self.x

        y = self.y

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "h": h,
                "w": w,
                "x": x,
                "y": y,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        h = d.pop("h")

        w = d.pop("w")

        x = d.pop("x")

        y = d.pop("y")

        panel_layout = cls(
            h=h,
            w=w,
            x=x,
            y=y,
        )

        return panel_layout
