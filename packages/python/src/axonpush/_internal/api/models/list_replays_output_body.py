from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.replay_dto import ReplayDTO


T = TypeVar("T", bound="ListReplaysOutputBody")


@_attrs_define
class ListReplaysOutputBody:
    """
    Attributes:
        replays (list[ReplayDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    replays: list[ReplayDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.replay_dto import ReplayDTO

        replays: list[dict[str, Any]] | None
        if isinstance(self.replays, list):
            replays = []
            for replays_type_0_item_data in self.replays:
                replays_type_0_item = replays_type_0_item_data.to_dict()
                replays.append(replays_type_0_item)

        else:
            replays = self.replays

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "replays": replays,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.replay_dto import ReplayDTO

        d = dict(src_dict)

        def _parse_replays(data: object) -> list[ReplayDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                replays_type_0 = []
                _replays_type_0 = data
                for replays_type_0_item_data in _replays_type_0:
                    replays_type_0_item = ReplayDTO.from_dict(replays_type_0_item_data)

                    replays_type_0.append(replays_type_0_item)

                return replays_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReplayDTO] | None, data)

        replays = _parse_replays(d.pop("replays"))

        schema = d.pop("$schema", UNSET)

        list_replays_output_body = cls(
            replays=replays,
            schema=schema,
        )

        return list_replays_output_body
