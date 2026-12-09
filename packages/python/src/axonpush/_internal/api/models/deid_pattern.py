from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deid_pattern_action import DeidPatternAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeidPattern")


@_attrs_define
class DeidPattern:
    """
    Attributes:
        action (DeidPatternAction):
        name (str):
        pattern (str):
    """

    action: DeidPatternAction
    name: str
    pattern: str

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        name = self.name

        pattern = self.pattern

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "name": name,
                "pattern": pattern,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = DeidPatternAction(d.pop("action"))

        name = d.pop("name")

        pattern = d.pop("pattern")

        deid_pattern = cls(
            action=action,
            name=name,
            pattern=pattern,
        )

        return deid_pattern
