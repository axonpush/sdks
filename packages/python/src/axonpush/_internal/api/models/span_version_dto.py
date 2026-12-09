from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_dto import EventDTO
    from ..models.span_field_change import SpanFieldChange


T = TypeVar("T", bound="SpanVersionDTO")


@_attrs_define
class SpanVersionDTO:
    """
    Attributes:
        changes (list[SpanFieldChange] | None): What differs from the previous version; empty for version 1
        event_id (str):
        latest (bool):
        occurred_at (str):
        received_at (str):
        span (EventDTO):
        version (int): 1 for the first version received
    """

    changes: list[SpanFieldChange] | None
    event_id: str
    latest: bool
    occurred_at: str
    received_at: str
    span: EventDTO
    version: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.event_dto import EventDTO
        from ..models.span_field_change import SpanFieldChange

        changes: list[dict[str, Any]] | None
        if isinstance(self.changes, list):
            changes = []
            for changes_type_0_item_data in self.changes:
                changes_type_0_item = changes_type_0_item_data.to_dict()
                changes.append(changes_type_0_item)

        else:
            changes = self.changes

        event_id = self.event_id

        latest = self.latest

        occurred_at = self.occurred_at

        received_at = self.received_at

        span = self.span.to_dict()

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "changes": changes,
                "eventId": event_id,
                "latest": latest,
                "occurredAt": occurred_at,
                "receivedAt": received_at,
                "span": span,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_dto import EventDTO
        from ..models.span_field_change import SpanFieldChange

        d = dict(src_dict)

        def _parse_changes(data: object) -> list[SpanFieldChange] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                changes_type_0 = []
                _changes_type_0 = data
                for changes_type_0_item_data in _changes_type_0:
                    changes_type_0_item = SpanFieldChange.from_dict(
                        changes_type_0_item_data
                    )

                    changes_type_0.append(changes_type_0_item)

                return changes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpanFieldChange] | None, data)

        changes = _parse_changes(d.pop("changes"))

        event_id = d.pop("eventId")

        latest = d.pop("latest")

        occurred_at = d.pop("occurredAt")

        received_at = d.pop("receivedAt")

        span = EventDTO.from_dict(d.pop("span"))

        version = d.pop("version")

        span_version_dto = cls(
            changes=changes,
            event_id=event_id,
            latest=latest,
            occurred_at=occurred_at,
            received_at=received_at,
            span=span,
            version=version,
        )

        return span_version_dto
