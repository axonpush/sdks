from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dashboard_variable_name import DashboardVariableName
from ..types import UNSET, Unset

T = TypeVar("T", bound="DashboardVariable")


@_attrs_define
class DashboardVariable:
    """
    Attributes:
        name (DashboardVariableName): environment: scope panels to an environment (id or slug). service: limit panels to
            one service.name
        default (str | Unset): Initial value; empty means all
    """

    name: DashboardVariableName
    default: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name.value

        default = self.default

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if default is not UNSET:
            field_dict["default"] = default

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = DashboardVariableName(d.pop("name"))

        default = d.pop("default", UNSET)

        dashboard_variable = cls(
            name=name,
            default=default,
        )

        return dashboard_variable
