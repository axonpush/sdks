from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DashboardSummary")


@_attrs_define
class DashboardSummary:
    """
    Attributes:
        app_id (str): Pinned app; empty for every app
        created_at (str):
        created_by (str):
        description (str):
        environment_id (str): Pinned environment; empty for every environment
        id (str):
        panel_count (int):
        title (str):
        updated_at (str): Pass back as expectedUpdatedAt to guard against overwriting someone else's change
        updated_by (str):
        workspace_id (str): Pinned workspace; empty for the whole organisation
    """

    app_id: str
    created_at: str
    created_by: str
    description: str
    environment_id: str
    id: str
    panel_count: int
    title: str
    updated_at: str
    updated_by: str
    workspace_id: str

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        created_at = self.created_at

        created_by = self.created_by

        description = self.description

        environment_id = self.environment_id

        id = self.id

        panel_count = self.panel_count

        title = self.title

        updated_at = self.updated_at

        updated_by = self.updated_by

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "createdAt": created_at,
                "createdBy": created_by,
                "description": description,
                "environmentId": environment_id,
                "id": id,
                "panelCount": panel_count,
                "title": title,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
                "workspaceId": workspace_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("appId")

        created_at = d.pop("createdAt")

        created_by = d.pop("createdBy")

        description = d.pop("description")

        environment_id = d.pop("environmentId")

        id = d.pop("id")

        panel_count = d.pop("panelCount")

        title = d.pop("title")

        updated_at = d.pop("updatedAt")

        updated_by = d.pop("updatedBy")

        workspace_id = d.pop("workspaceId")

        dashboard_summary = cls(
            app_id=app_id,
            created_at=created_at,
            created_by=created_by,
            description=description,
            environment_id=environment_id,
            id=id,
            panel_count=panel_count,
            title=title,
            updated_at=updated_at,
            updated_by=updated_by,
            workspace_id=workspace_id,
        )

        return dashboard_summary
