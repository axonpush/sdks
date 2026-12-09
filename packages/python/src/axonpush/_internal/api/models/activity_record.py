from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.activity_observation import ActivityObservation
    from ..models.activity_record_names import ActivityRecordNames


T = TypeVar("T", bound="ActivityRecord")


@_attrs_define
class ActivityRecord:
    """
    Attributes:
        observation (ActivityObservation):
        projected_at (datetime.datetime | None):
        received_at (datetime.datetime):
        label (str | Unset): Plain-language title from the matching event rule's label, with placeholders filled in
        masked (list[str] | None | Unset):
        names (ActivityRecordNames | Unset): Display names of the records this observation references, keyed by type:id
    """

    observation: ActivityObservation
    projected_at: datetime.datetime | None
    received_at: datetime.datetime
    label: str | Unset = UNSET
    masked: list[str] | None | Unset = UNSET
    names: ActivityRecordNames | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.activity_observation import ActivityObservation
        from ..models.activity_record_names import ActivityRecordNames

        observation = self.observation.to_dict()

        projected_at: None | str
        if isinstance(self.projected_at, datetime.datetime):
            projected_at = self.projected_at.isoformat()
        else:
            projected_at = self.projected_at

        received_at = self.received_at.isoformat()

        label = self.label

        masked: list[str] | None | Unset
        if isinstance(self.masked, Unset):
            masked = UNSET
        elif isinstance(self.masked, list):
            masked = self.masked

        else:
            masked = self.masked

        names: dict[str, Any] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = self.names.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "observation": observation,
                "projectedAt": projected_at,
                "receivedAt": received_at,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label
        if masked is not UNSET:
            field_dict["masked"] = masked
        if names is not UNSET:
            field_dict["names"] = names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.activity_observation import ActivityObservation
        from ..models.activity_record_names import ActivityRecordNames

        d = dict(src_dict)
        observation = ActivityObservation.from_dict(d.pop("observation"))

        def _parse_projected_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                projected_at_type_0 = isoparse(data)

                return projected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        projected_at = _parse_projected_at(d.pop("projectedAt"))

        received_at = isoparse(d.pop("receivedAt"))

        label = d.pop("label", UNSET)

        def _parse_masked(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                masked_type_0 = cast(list[str], data)

                return masked_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        masked = _parse_masked(d.pop("masked", UNSET))

        _names = d.pop("names", UNSET)
        names: ActivityRecordNames | Unset
        if isinstance(_names, Unset):
            names = UNSET
        else:
            names = ActivityRecordNames.from_dict(_names)

        activity_record = cls(
            observation=observation,
            projected_at=projected_at,
            received_at=received_at,
            label=label,
            masked=masked,
            names=names,
        )

        return activity_record
