"""Generated typed operations facade; regenerate with tools/generate-operations.py."""

from __future__ import annotations
from collections.abc import Mapping
from typing import Any, TYPE_CHECKING
from axonpush._internal.api.models import (
    CreateDashboardInputBody,
    Dashboard,
    DeleteDashboardOutputBody,
    ListDashboardsOutputBody,
    UpdateDashboardInputBody,
    ValidateDashboardInputBody,
    ValidateDashboardOutputBody,
)

if TYPE_CHECKING:
    from axonpush.resources._base import AsyncClientProtocol, SyncClientProtocol
from axonpush._internal.api.api.dashboards import dashboards_list as _list_op
from axonpush._internal.api.api.dashboards import dashboards_create as _create_op
from axonpush._internal.api.api.dashboards import dashboards_validate as _validate_op
from axonpush._internal.api.api.dashboards import dashboards_delete as _delete_op
from axonpush._internal.api.api.dashboards import dashboards_get as _get_op
from axonpush._internal.api.api.dashboards import dashboards_update as _update_op


class Dashboards:
    def __init__(self, client: SyncClientProtocol) -> None:
        self._client = client

    def list(self, params: Mapping[str, Any] | None = None) -> ListDashboardsOutputBody | None:
        """List dashboards."""
        return self._client._invoke(
            _list_op, **{k: v for k, v in (params or {}).items() if v is not None}
        )

    def create(self, body: CreateDashboardInputBody) -> Dashboard | None:
        """Create a dashboard from a panel spec."""
        return self._client._invoke(_create_op, body=body)

    def validate(self, body: ValidateDashboardInputBody) -> ValidateDashboardOutputBody | None:
        """Check a dashboard spec without saving it."""
        return self._client._invoke(_validate_op, body=body)

    def delete(self, dashboard_id: str) -> DeleteDashboardOutputBody | None:
        """Delete a dashboard."""
        return self._client._invoke(_delete_op, dashboard_id=dashboard_id)

    def get(self, dashboard_id: str) -> Dashboard | None:
        """Get a dashboard with its full panel spec."""
        return self._client._invoke(_get_op, dashboard_id=dashboard_id)

    def update(self, dashboard_id: str, body: UpdateDashboardInputBody) -> Dashboard | None:
        """Change a dashboard's title, description, spec or pinning."""
        return self._client._invoke(_update_op, dashboard_id=dashboard_id, body=body)


class AsyncDashboards:
    def __init__(self, client: AsyncClientProtocol) -> None:
        self._client = client

    async def list(
        self, params: Mapping[str, Any] | None = None
    ) -> ListDashboardsOutputBody | None:
        """List dashboards."""
        return await self._client._invoke(
            _list_op, **{k: v for k, v in (params or {}).items() if v is not None}
        )

    async def create(self, body: CreateDashboardInputBody) -> Dashboard | None:
        """Create a dashboard from a panel spec."""
        return await self._client._invoke(_create_op, body=body)

    async def validate(
        self, body: ValidateDashboardInputBody
    ) -> ValidateDashboardOutputBody | None:
        """Check a dashboard spec without saving it."""
        return await self._client._invoke(_validate_op, body=body)

    async def delete(self, dashboard_id: str) -> DeleteDashboardOutputBody | None:
        """Delete a dashboard."""
        return await self._client._invoke(_delete_op, dashboard_id=dashboard_id)

    async def get(self, dashboard_id: str) -> Dashboard | None:
        """Get a dashboard with its full panel spec."""
        return await self._client._invoke(_get_op, dashboard_id=dashboard_id)

    async def update(self, dashboard_id: str, body: UpdateDashboardInputBody) -> Dashboard | None:
        """Change a dashboard's title, description, spec or pinning."""
        return await self._client._invoke(_update_op, dashboard_id=dashboard_id, body=body)
