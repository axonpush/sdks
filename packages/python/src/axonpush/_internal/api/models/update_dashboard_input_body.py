from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_spec import DashboardSpec


T = TypeVar("T", bound="UpdateDashboardInputBody")


@_attrs_define
class UpdateDashboardInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        environment_id (str | Unset): Empty string unpins
        expected_updated_at (str | Unset): updatedAt from your last read; the update fails with 409 if the dashboard
            changed since
        spec (DashboardSpec | Unset):
        title (str | Unset):
        workspace_id (str | Unset): Empty string unpins
    """

    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    environment_id: str | Unset = UNSET
    expected_updated_at: str | Unset = UNSET
    spec: DashboardSpec | Unset = UNSET
    title: str | Unset = UNSET
    workspace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dashboard_spec import DashboardSpec

        schema = self.schema

        description = self.description

        environment_id = self.environment_id

        expected_updated_at = self.expected_updated_at

        spec: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spec, Unset):
            spec = self.spec.to_dict()

        title = self.title

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if expected_updated_at is not UNSET:
            field_dict["expectedUpdatedAt"] = expected_updated_at
        if spec is not UNSET:
            field_dict["spec"] = spec
        if title is not UNSET:
            field_dict["title"] = title
        if workspace_id is not UNSET:
            field_dict["workspaceId"] = workspace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_spec import DashboardSpec

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        environment_id = d.pop("environmentId", UNSET)

        expected_updated_at = d.pop("expectedUpdatedAt", UNSET)

        _spec = d.pop("spec", UNSET)
        spec: DashboardSpec | Unset
        if isinstance(_spec, Unset):
            spec = UNSET
        else:
            spec = DashboardSpec.from_dict(_spec)

        title = d.pop("title", UNSET)

        workspace_id = d.pop("workspaceId", UNSET)

        update_dashboard_input_body = cls(
            schema=schema,
            description=description,
            environment_id=environment_id,
            expected_updated_at=expected_updated_at,
            spec=spec,
            title=title,
            workspace_id=workspace_id,
        )

        return update_dashboard_input_body
