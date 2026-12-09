from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.related_trace import RelatedTrace


T = TypeVar("T", bound="RelatedOutputBody")


@_attrs_define
class RelatedOutputBody:
    """
    Attributes:
        caused_by (list[RelatedTrace] | None):
        led_to (list[RelatedTrace] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    caused_by: list[RelatedTrace] | None
    led_to: list[RelatedTrace] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.related_trace import RelatedTrace

        caused_by: list[dict[str, Any]] | None
        if isinstance(self.caused_by, list):
            caused_by = []
            for caused_by_type_0_item_data in self.caused_by:
                caused_by_type_0_item = caused_by_type_0_item_data.to_dict()
                caused_by.append(caused_by_type_0_item)

        else:
            caused_by = self.caused_by

        led_to: list[dict[str, Any]] | None
        if isinstance(self.led_to, list):
            led_to = []
            for led_to_type_0_item_data in self.led_to:
                led_to_type_0_item = led_to_type_0_item_data.to_dict()
                led_to.append(led_to_type_0_item)

        else:
            led_to = self.led_to

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "causedBy": caused_by,
                "ledTo": led_to,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.related_trace import RelatedTrace

        d = dict(src_dict)

        def _parse_caused_by(data: object) -> list[RelatedTrace] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                caused_by_type_0 = []
                _caused_by_type_0 = data
                for caused_by_type_0_item_data in _caused_by_type_0:
                    caused_by_type_0_item = RelatedTrace.from_dict(
                        caused_by_type_0_item_data
                    )

                    caused_by_type_0.append(caused_by_type_0_item)

                return caused_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RelatedTrace] | None, data)

        caused_by = _parse_caused_by(d.pop("causedBy"))

        def _parse_led_to(data: object) -> list[RelatedTrace] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                led_to_type_0 = []
                _led_to_type_0 = data
                for led_to_type_0_item_data in _led_to_type_0:
                    led_to_type_0_item = RelatedTrace.from_dict(led_to_type_0_item_data)

                    led_to_type_0.append(led_to_type_0_item)

                return led_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RelatedTrace] | None, data)

        led_to = _parse_led_to(d.pop("ledTo"))

        schema = d.pop("$schema", UNSET)

        related_output_body = cls(
            caused_by=caused_by,
            led_to=led_to,
            schema=schema,
        )

        return related_output_body
