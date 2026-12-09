from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.override import Override


T = TypeVar("T", bound="OverridesOutputBody")


@_attrs_define
class OverridesOutputBody:
    """
    Attributes:
        overrides (list[Override] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    overrides: list[Override] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.override import Override

        overrides: list[dict[str, Any]] | None
        if isinstance(self.overrides, list):
            overrides = []
            for overrides_type_0_item_data in self.overrides:
                overrides_type_0_item = overrides_type_0_item_data.to_dict()
                overrides.append(overrides_type_0_item)

        else:
            overrides = self.overrides

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "overrides": overrides,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.override import Override

        d = dict(src_dict)

        def _parse_overrides(data: object) -> list[Override] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                overrides_type_0 = []
                _overrides_type_0 = data
                for overrides_type_0_item_data in _overrides_type_0:
                    overrides_type_0_item = Override.from_dict(
                        overrides_type_0_item_data
                    )

                    overrides_type_0.append(overrides_type_0_item)

                return overrides_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Override] | None, data)

        overrides = _parse_overrides(d.pop("overrides"))

        schema = d.pop("$schema", UNSET)

        overrides_output_body = cls(
            overrides=overrides,
            schema=schema,
        )

        return overrides_output_body
