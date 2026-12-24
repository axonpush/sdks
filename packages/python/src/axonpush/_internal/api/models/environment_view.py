from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_view_chosen import EnvironmentViewChosen
from ..types import UNSET, Unset

T = TypeVar("T", bound="EnvironmentView")


@_attrs_define
class EnvironmentView:
    """
    Attributes:
        chosen (EnvironmentViewChosen): Why this one: requested by the caller, marked production, or the only one the
            API key may read
        is_production (bool):
        id (str | Unset):
        name (str | Unset):
        slug (str | Unset):
    """

    chosen: EnvironmentViewChosen
    is_production: bool
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    slug: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        chosen = self.chosen.value

        is_production = self.is_production

        id = self.id

        name = self.name

        slug = self.slug

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "chosen": chosen,
                "isProduction": is_production,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if slug is not UNSET:
            field_dict["slug"] = slug

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chosen = EnvironmentViewChosen(d.pop("chosen"))

        is_production = d.pop("isProduction")

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        slug = d.pop("slug", UNSET)

        environment_view = cls(
            chosen=chosen,
            is_production=is_production,
            id=id,
            name=name,
            slug=slug,
        )

        return environment_view
