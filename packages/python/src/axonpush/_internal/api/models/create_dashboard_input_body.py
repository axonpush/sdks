from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_spec import DashboardSpec


T = TypeVar("T", bound="CreateDashboardInputBody")


@_attrs_define
class CreateDashboardInputBody:
    """
    Attributes:
        spec (DashboardSpec):
        title (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        environment_id (str | Unset): Pin to an environment (id or slug); omit for every environment
        workspace_id (str | Unset): Pin to a workspace; omit for the whole organisation
    """

    spec: DashboardSpec
    title: str
    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    environment_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dashboard_spec import DashboardSpec

        spec = self.spec.to_dict()

        title = self.title

        schema = self.schema

        description = self.description

        environment_id = self.environment_id

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spec": spec,
                "title": title,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if workspace_id is not UNSET:
            field_dict["workspaceId"] = workspace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_spec import DashboardSpec

        d = dict(src_dict)
        spec = DashboardSpec.from_dict(d.pop("spec"))

        title = d.pop("title")

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        environment_id = d.pop("environmentId", UNSET)

        workspace_id = d.pop("workspaceId", UNSET)

        create_dashboard_input_body = cls(
            spec=spec,
            title=title,
            schema=schema,
            description=description,
            environment_id=environment_id,
            workspace_id=workspace_id,
        )

        return create_dashboard_input_body
