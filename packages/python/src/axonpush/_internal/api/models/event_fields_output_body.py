from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_field_dto import EventFieldDTO


T = TypeVar("T", bound="EventFieldsOutputBody")


@_attrs_define
class EventFieldsOutputBody:
    """
    Attributes:
        fields (list[EventFieldDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    fields: list[EventFieldDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.event_field_dto import EventFieldDTO

        fields: list[dict[str, Any]] | None
        if isinstance(self.fields, list):
            fields = []
            for fields_type_0_item_data in self.fields:
                fields_type_0_item = fields_type_0_item_data.to_dict()
                fields.append(fields_type_0_item)

        else:
            fields = self.fields

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "fields": fields,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_field_dto import EventFieldDTO

        d = dict(src_dict)

        def _parse_fields(data: object) -> list[EventFieldDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fields_type_0 = []
                _fields_type_0 = data
                for fields_type_0_item_data in _fields_type_0:
                    fields_type_0_item = EventFieldDTO.from_dict(
                        fields_type_0_item_data
                    )

                    fields_type_0.append(fields_type_0_item)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EventFieldDTO] | None, data)

        fields = _parse_fields(d.pop("fields"))

        schema = d.pop("$schema", UNSET)

        event_fields_output_body = cls(
            fields=fields,
            schema=schema,
        )

        return event_fields_output_body
