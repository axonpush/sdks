from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QueueBody")


@_attrs_define
class QueueBody:
    """
    Attributes:
        config_ids (list[str] | None):
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        assignees (list[str] | None | Unset):
        blind (bool | Unset):
        description (str | Unset):
        required_reviews (int | Unset):
    """

    config_ids: list[str] | None
    name: str
    schema: str | Unset = UNSET
    assignees: list[str] | None | Unset = UNSET
    blind: bool | Unset = UNSET
    description: str | Unset = UNSET
    required_reviews: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        config_ids: list[str] | None
        if isinstance(self.config_ids, list):
            config_ids = self.config_ids

        else:
            config_ids = self.config_ids

        name = self.name

        schema = self.schema

        assignees: list[str] | None | Unset
        if isinstance(self.assignees, Unset):
            assignees = UNSET
        elif isinstance(self.assignees, list):
            assignees = self.assignees

        else:
            assignees = self.assignees

        blind = self.blind

        description = self.description

        required_reviews = self.required_reviews

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "configIds": config_ids,
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if assignees is not UNSET:
            field_dict["assignees"] = assignees
        if blind is not UNSET:
            field_dict["blind"] = blind
        if description is not UNSET:
            field_dict["description"] = description
        if required_reviews is not UNSET:
            field_dict["requiredReviews"] = required_reviews

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_config_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                config_ids_type_0 = cast(list[str], data)

                return config_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        config_ids = _parse_config_ids(d.pop("configIds"))

        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        def _parse_assignees(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assignees_type_0 = cast(list[str], data)

                return assignees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        assignees = _parse_assignees(d.pop("assignees", UNSET))

        blind = d.pop("blind", UNSET)

        description = d.pop("description", UNSET)

        required_reviews = d.pop("requiredReviews", UNSET)

        queue_body = cls(
            config_ids=config_ids,
            name=name,
            schema=schema,
            assignees=assignees,
            blind=blind,
            description=description,
            required_reviews=required_reviews,
        )

        return queue_body
