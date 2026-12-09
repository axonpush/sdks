from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.add_items_input_body_assign import AddItemsInputBodyAssign
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.queue_target import QueueTarget


T = TypeVar("T", bound="AddItemsInputBody")


@_attrs_define
class AddItemsInputBody:
    """
    Attributes:
        items (list[QueueTarget] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        assign (AddItemsInputBodyAssign | Unset): round_robin spreads the items over the queue's assignees
    """

    items: list[QueueTarget] | None
    schema: str | Unset = UNSET
    assign: AddItemsInputBodyAssign | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.queue_target import QueueTarget

        items: list[dict[str, Any]] | None
        if isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        schema = self.schema

        assign: str | Unset = UNSET
        if not isinstance(self.assign, Unset):
            assign = self.assign.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if assign is not UNSET:
            field_dict["assign"] = assign

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.queue_target import QueueTarget

        d = dict(src_dict)

        def _parse_items(data: object) -> list[QueueTarget] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = QueueTarget.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QueueTarget] | None, data)

        items = _parse_items(d.pop("items"))

        schema = d.pop("$schema", UNSET)

        _assign = d.pop("assign", UNSET)
        assign: AddItemsInputBodyAssign | Unset
        if isinstance(_assign, Unset):
            assign = UNSET
        else:
            assign = AddItemsInputBodyAssign(_assign)

        add_items_input_body = cls(
            items=items,
            schema=schema,
            assign=assign,
        )

        return add_items_input_body
