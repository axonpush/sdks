from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.missed import Missed


T = TypeVar("T", bound="MissedOutputBody")


@_attrs_define
class MissedOutputBody:
    """
    Attributes:
        missed (list[Missed] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    missed: list[Missed] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.missed import Missed

        missed: list[dict[str, Any]] | None
        if isinstance(self.missed, list):
            missed = []
            for missed_type_0_item_data in self.missed:
                missed_type_0_item = missed_type_0_item_data.to_dict()
                missed.append(missed_type_0_item)

        else:
            missed = self.missed

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "missed": missed,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.missed import Missed

        d = dict(src_dict)

        def _parse_missed(data: object) -> list[Missed] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                missed_type_0 = []
                _missed_type_0 = data
                for missed_type_0_item_data in _missed_type_0:
                    missed_type_0_item = Missed.from_dict(missed_type_0_item_data)

                    missed_type_0.append(missed_type_0_item)

                return missed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Missed] | None, data)

        missed = _parse_missed(d.pop("missed"))

        schema = d.pop("$schema", UNSET)

        missed_output_body = cls(
            missed=missed,
            schema=schema,
        )

        return missed_output_body
