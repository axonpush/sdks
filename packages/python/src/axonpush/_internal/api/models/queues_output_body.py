from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.queue_dto import QueueDTO


T = TypeVar("T", bound="QueuesOutputBody")


@_attrs_define
class QueuesOutputBody:
    """
    Attributes:
        queues (list[QueueDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    queues: list[QueueDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.queue_dto import QueueDTO

        queues: list[dict[str, Any]] | None
        if isinstance(self.queues, list):
            queues = []
            for queues_type_0_item_data in self.queues:
                queues_type_0_item = queues_type_0_item_data.to_dict()
                queues.append(queues_type_0_item)

        else:
            queues = self.queues

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "queues": queues,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.queue_dto import QueueDTO

        d = dict(src_dict)

        def _parse_queues(data: object) -> list[QueueDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                queues_type_0 = []
                _queues_type_0 = data
                for queues_type_0_item_data in _queues_type_0:
                    queues_type_0_item = QueueDTO.from_dict(queues_type_0_item_data)

                    queues_type_0.append(queues_type_0_item)

                return queues_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QueueDTO] | None, data)

        queues = _parse_queues(d.pop("queues"))

        schema = d.pop("$schema", UNSET)

        queues_output_body = cls(
            queues=queues,
            schema=schema,
        )

        return queues_output_body
