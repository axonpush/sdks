from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.starter_change_starters_type_0_item import StarterChangeStartersType0Item
from ..types import UNSET, Unset

T = TypeVar("T", bound="StarterChange")


@_attrs_define
class StarterChange:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        environment_id (str | Unset): Environment id or slug; defaults to production
        starters (list[StarterChangeStartersType0Item] | None | Unset): Which rules; all when omitted
    """

    schema: str | Unset = UNSET
    environment_id: str | Unset = UNSET
    starters: list[StarterChangeStartersType0Item] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        environment_id = self.environment_id

        starters: list[str] | None | Unset
        if isinstance(self.starters, Unset):
            starters = UNSET
        elif isinstance(self.starters, list):
            starters = []
            for starters_type_0_item_data in self.starters:
                starters_type_0_item = starters_type_0_item_data.value
                starters.append(starters_type_0_item)

        else:
            starters = self.starters

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if starters is not UNSET:
            field_dict["starters"] = starters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        environment_id = d.pop("environmentId", UNSET)

        def _parse_starters(
            data: object,
        ) -> list[StarterChangeStartersType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                starters_type_0 = []
                _starters_type_0 = data
                for starters_type_0_item_data in _starters_type_0:
                    starters_type_0_item = StarterChangeStartersType0Item(
                        starters_type_0_item_data
                    )

                    starters_type_0.append(starters_type_0_item)

                return starters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[StarterChangeStartersType0Item] | None | Unset, data)

        starters = _parse_starters(d.pop("starters", UNSET))

        starter_change = cls(
            schema=schema,
            environment_id=environment_id,
            starters=starters,
        )

        return starter_change
