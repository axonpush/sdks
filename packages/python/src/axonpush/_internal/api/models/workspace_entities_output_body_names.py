from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.activity_ref_name import ActivityRefName


T = TypeVar("T", bound="WorkspaceEntitiesOutputBodyNames")


@_attrs_define
class WorkspaceEntitiesOutputBodyNames:
    """Display names of the entities, their links and ref fields, keyed by type:id"""

    additional_properties: dict[str, ActivityRefName] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.activity_ref_name import ActivityRefName

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.activity_ref_name import ActivityRefName

        d = dict(src_dict)
        workspace_entities_output_body_names = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ActivityRefName.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        workspace_entities_output_body_names.additional_properties = (
            additional_properties
        )
        return workspace_entities_output_body_names

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ActivityRefName:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ActivityRefName) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
