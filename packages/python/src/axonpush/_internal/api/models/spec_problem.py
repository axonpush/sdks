from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SpecProblem")


@_attrs_define
class SpecProblem:
    """
    Attributes:
        message (str):
        path (str): Location in the spec, such as panels[2].query
        panel_id (str | Unset):
    """

    message: str
    path: str
    panel_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        path = self.path

        panel_id = self.panel_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
                "path": path,
            }
        )
        if panel_id is not UNSET:
            field_dict["panelId"] = panel_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        path = d.pop("path")

        panel_id = d.pop("panelId", UNSET)

        spec_problem = cls(
            message=message,
            path=path,
            panel_id=panel_id,
        )

        return spec_problem
