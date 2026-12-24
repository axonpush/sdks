from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PresetEstimate")


@_attrs_define
class PresetEstimate:
    """
    Attributes:
        events (int): Stored events the preset matches
        exact (bool): False when the numbers are scaled up from a sample
        percent (float): events as a share of totalEvents
        sampled (int): Events that were read to make the estimate
        total_events (int): All stored events of the app in the same time
    """

    events: int
    exact: bool
    percent: float
    sampled: int
    total_events: int

    def to_dict(self) -> dict[str, Any]:
        events = self.events

        exact = self.exact

        percent = self.percent

        sampled = self.sampled

        total_events = self.total_events

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "events": events,
                "exact": exact,
                "percent": percent,
                "sampled": sampled,
                "totalEvents": total_events,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        events = d.pop("events")

        exact = d.pop("exact")

        percent = d.pop("percent")

        sampled = d.pop("sampled")

        total_events = d.pop("totalEvents")

        preset_estimate = cls(
            events=events,
            exact=exact,
            percent=percent,
            sampled=sampled,
            total_events=total_events,
        )

        return preset_estimate
