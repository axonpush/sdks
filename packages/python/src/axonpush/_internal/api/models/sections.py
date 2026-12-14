from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Sections")


@_attrs_define
class Sections:
    """
    Attributes:
        changes (bool):
        failures (bool):
        latency (bool):
        outcomes (bool):
        reliability (bool):
        spend (bool):
    """

    changes: bool
    failures: bool
    latency: bool
    outcomes: bool
    reliability: bool
    spend: bool

    def to_dict(self) -> dict[str, Any]:
        changes = self.changes

        failures = self.failures

        latency = self.latency

        outcomes = self.outcomes

        reliability = self.reliability

        spend = self.spend

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "changes": changes,
                "failures": failures,
                "latency": latency,
                "outcomes": outcomes,
                "reliability": reliability,
                "spend": spend,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        changes = d.pop("changes")

        failures = d.pop("failures")

        latency = d.pop("latency")

        outcomes = d.pop("outcomes")

        reliability = d.pop("reliability")

        spend = d.pop("spend")

        sections = cls(
            changes=changes,
            failures=failures,
            latency=latency,
            outcomes=outcomes,
            reliability=reliability,
            spend=spend,
        )

        return sections
