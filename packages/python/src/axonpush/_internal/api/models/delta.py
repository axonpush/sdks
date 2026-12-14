from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Delta")


@_attrs_define
class Delta:
    """
    Attributes:
        change (float | None): current - previous; percentage points for rates
        change_pct (float | None): Relative change in percent; null when the previous value is zero
        current (float):
        previous (float | None):
    """

    change: float | None
    change_pct: float | None
    current: float
    previous: float | None

    def to_dict(self) -> dict[str, Any]:
        change: float | None
        change = self.change

        change_pct: float | None
        change_pct = self.change_pct

        current = self.current

        previous: float | None
        previous = self.previous

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "change": change,
                "changePct": change_pct,
                "current": current,
                "previous": previous,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_change(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        change = _parse_change(d.pop("change"))

        def _parse_change_pct(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        change_pct = _parse_change_pct(d.pop("changePct"))

        current = d.pop("current")

        def _parse_previous(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        previous = _parse_previous(d.pop("previous"))

        delta = cls(
            change=change,
            change_pct=change_pct,
            current=current,
            previous=previous,
        )

        return delta
