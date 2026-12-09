from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.event_query_output_body_kind import EventQueryOutputBodyKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column import Column
    from ..models.event_dto import EventDTO
    from ..models.stats_struct import StatsStruct


T = TypeVar("T", bound="EventQueryOutputBody")


@_attrs_define
class EventQueryOutputBody:
    """
    Attributes:
        columns (list[Column] | None):
        kind (EventQueryOutputBodyKind):
        rows (list[list[Any] | None] | None):
        stats (StatsStruct):
        warnings (list[str] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        events (list[EventDTO] | None | Unset):
    """

    columns: list[Column] | None
    kind: EventQueryOutputBodyKind
    rows: list[list[Any] | None] | None
    stats: StatsStruct
    warnings: list[str] | None
    schema: str | Unset = UNSET
    events: list[EventDTO] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.column import Column
        from ..models.event_dto import EventDTO
        from ..models.stats_struct import StatsStruct

        columns: list[dict[str, Any]] | None
        if isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

        kind = self.kind.value

        rows: list[list[Any] | None] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item: list[Any] | None
                if isinstance(rows_type_0_item_data, list):
                    rows_type_0_item = rows_type_0_item_data

                else:
                    rows_type_0_item = rows_type_0_item_data
                rows.append(rows_type_0_item)

        else:
            rows = self.rows

        stats = self.stats.to_dict()

        warnings: list[str] | None
        if isinstance(self.warnings, list):
            warnings = self.warnings

        else:
            warnings = self.warnings

        schema = self.schema

        events: list[dict[str, Any]] | None | Unset
        if isinstance(self.events, Unset):
            events = UNSET
        elif isinstance(self.events, list):
            events = []
            for events_type_0_item_data in self.events:
                events_type_0_item = events_type_0_item_data.to_dict()
                events.append(events_type_0_item)

        else:
            events = self.events

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "columns": columns,
                "kind": kind,
                "rows": rows,
                "stats": stats,
                "warnings": warnings,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if events is not UNSET:
            field_dict["events"] = events

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column import Column
        from ..models.event_dto import EventDTO
        from ..models.stats_struct import StatsStruct

        d = dict(src_dict)

        def _parse_columns(data: object) -> list[Column] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                columns_type_0 = []
                _columns_type_0 = data
                for columns_type_0_item_data in _columns_type_0:
                    columns_type_0_item = Column.from_dict(columns_type_0_item_data)

                    columns_type_0.append(columns_type_0_item)

                return columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Column] | None, data)

        columns = _parse_columns(d.pop("columns"))

        kind = EventQueryOutputBodyKind(d.pop("kind"))

        def _parse_rows(data: object) -> list[list[Any] | None] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:

                    def _parse_rows_type_0_item(data: object) -> list[Any] | None:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, list):
                                raise TypeError()
                            rows_type_0_item_type_0 = cast(list[Any], data)

                            return rows_type_0_item_type_0
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(list[Any] | None, data)

                    rows_type_0_item = _parse_rows_type_0_item(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[list[Any] | None] | None, data)

        rows = _parse_rows(d.pop("rows"))

        stats = StatsStruct.from_dict(d.pop("stats"))

        def _parse_warnings(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = cast(list[str], data)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        warnings = _parse_warnings(d.pop("warnings"))

        schema = d.pop("$schema", UNSET)

        def _parse_events(data: object) -> list[EventDTO] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                events_type_0 = []
                _events_type_0 = data
                for events_type_0_item_data in _events_type_0:
                    events_type_0_item = EventDTO.from_dict(events_type_0_item_data)

                    events_type_0.append(events_type_0_item)

                return events_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EventDTO] | None | Unset, data)

        events = _parse_events(d.pop("events", UNSET))

        event_query_output_body = cls(
            columns=columns,
            kind=kind,
            rows=rows,
            stats=stats,
            warnings=warnings,
            schema=schema,
            events=events,
        )

        return event_query_output_body
