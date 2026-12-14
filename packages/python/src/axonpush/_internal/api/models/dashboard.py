from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_spec import DashboardSpec
    from ..models.spec_problem import SpecProblem


T = TypeVar("T", bound="Dashboard")


@_attrs_define
class Dashboard:
    """
    Attributes:
        app_id (str): Pinned app; empty for every app
        created_at (str):
        created_by (str):
        description (str):
        environment_id (str): Pinned environment; empty for every environment
        id (str):
        panel_count (int):
        spec (DashboardSpec):
        title (str):
        updated_at (str): Pass back as expectedUpdatedAt to guard against overwriting someone else's change
        updated_by (str):
        warnings (list[SpecProblem] | None): Panels that compile at the spec's range but fail over 30 days
        workspace_id (str): Pinned workspace; empty for the whole organisation
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    app_id: str
    created_at: str
    created_by: str
    description: str
    environment_id: str
    id: str
    panel_count: int
    spec: DashboardSpec
    title: str
    updated_at: str
    updated_by: str
    warnings: list[SpecProblem] | None
    workspace_id: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dashboard_spec import DashboardSpec
        from ..models.spec_problem import SpecProblem

        app_id = self.app_id

        created_at = self.created_at

        created_by = self.created_by

        description = self.description

        environment_id = self.environment_id

        id = self.id

        panel_count = self.panel_count

        spec = self.spec.to_dict()

        title = self.title

        updated_at = self.updated_at

        updated_by = self.updated_by

        warnings: list[dict[str, Any]] | None
        if isinstance(self.warnings, list):
            warnings = []
            for warnings_type_0_item_data in self.warnings:
                warnings_type_0_item = warnings_type_0_item_data.to_dict()
                warnings.append(warnings_type_0_item)

        else:
            warnings = self.warnings

        workspace_id = self.workspace_id

        schema = self.schema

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
                "spec": spec,
                "title": title,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
                "warnings": warnings,
                "workspaceId": workspace_id,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_spec import DashboardSpec
        from ..models.spec_problem import SpecProblem

        d = dict(src_dict)
        app_id = d.pop("appId")

        created_at = d.pop("createdAt")

        created_by = d.pop("createdBy")

        description = d.pop("description")

        environment_id = d.pop("environmentId")

        id = d.pop("id")

        panel_count = d.pop("panelCount")

        spec = DashboardSpec.from_dict(d.pop("spec"))

        title = d.pop("title")

        updated_at = d.pop("updatedAt")

        updated_by = d.pop("updatedBy")

        def _parse_warnings(data: object) -> list[SpecProblem] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = []
                _warnings_type_0 = data
                for warnings_type_0_item_data in _warnings_type_0:
                    warnings_type_0_item = SpecProblem.from_dict(
                        warnings_type_0_item_data
                    )

                    warnings_type_0.append(warnings_type_0_item)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpecProblem] | None, data)

        warnings = _parse_warnings(d.pop("warnings"))

        workspace_id = d.pop("workspaceId")

        schema = d.pop("$schema", UNSET)

        dashboard = cls(
            app_id=app_id,
            created_at=created_at,
            created_by=created_by,
            description=description,
            environment_id=environment_id,
            id=id,
            panel_count=panel_count,
            spec=spec,
            title=title,
            updated_at=updated_at,
            updated_by=updated_by,
            warnings=warnings,
            workspace_id=workspace_id,
            schema=schema,
        )

        return dashboard
