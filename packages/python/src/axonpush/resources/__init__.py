"""Resource classes wiring the public facade to the generated client.

Each resource maps to a slice of the Go/Huma contract and exposes a sync
class plus an ``Async`` prefixed sibling:
``events``, ``channels``, ``apps``, ``environments``, ``webhooks``,
``traces`` (alias ``traces_v2``), ``organizations``, ``alerts``,
``analytics``, ``capabilities``, ``errors``, ``workspaces``, ``templates``, ``dashboards``,
``observations``, ``activity``, ``telemetry``, ``workflows`` and ``audit``.
"""

from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from axonpush.resources.activity import Activity, AsyncActivity
    from axonpush.resources.alerts import Alerts, AsyncAlerts
    from axonpush.resources.analytics import Analytics, AsyncAnalytics
    from axonpush.resources.apps import Apps, AsyncApps
    from axonpush.resources.audit import AsyncAudit, Audit
    from axonpush.resources.capabilities import AsyncCapabilities, Capabilities
    from axonpush.resources.channels import AsyncChannels, Channels
    from axonpush.resources.dashboards import AsyncDashboards, Dashboards
    from axonpush.resources.environments import AsyncEnvironments, Environments
    from axonpush.resources.errors import AsyncErrors, Errors
    from axonpush.resources.events import AsyncEvents, Events
    from axonpush.resources.observations import AsyncObservations, Observations
    from axonpush.resources.organizations import AsyncOrganizations, Organizations
    from axonpush.resources.telemetry import AsyncTelemetry, Telemetry
    from axonpush.resources.templates import AsyncTemplates, Templates
    from axonpush.resources.traces import AsyncTraces, Traces
    from axonpush.resources.traces_v2 import AsyncTracesV2, TracesV2
    from axonpush.resources.webhooks import AsyncWebhooks, Webhooks
    from axonpush.resources.workflows import AsyncWorkflows, Workflows
    from axonpush.resources.workspaces import AsyncWorkspaces, Workspaces

_MODULE_OF = {
    "Activity": "activity",
    "Alerts": "alerts",
    "Analytics": "analytics",
    "Apps": "apps",
    "AsyncActivity": "activity",
    "AsyncAlerts": "alerts",
    "AsyncAnalytics": "analytics",
    "AsyncApps": "apps",
    "AsyncAudit": "audit",
    "AsyncCapabilities": "capabilities",
    "AsyncChannels": "channels",
    "AsyncDashboards": "dashboards",
    "AsyncEnvironments": "environments",
    "AsyncErrors": "errors",
    "AsyncEvents": "events",
    "AsyncObservations": "observations",
    "AsyncOrganizations": "organizations",
    "AsyncTelemetry": "telemetry",
    "AsyncTemplates": "templates",
    "AsyncTraces": "traces",
    "AsyncTracesV2": "traces_v2",
    "AsyncWebhooks": "webhooks",
    "AsyncWorkflows": "workflows",
    "AsyncWorkspaces": "workspaces",
    "Audit": "audit",
    "Capabilities": "capabilities",
    "Channels": "channels",
    "Dashboards": "dashboards",
    "Environments": "environments",
    "Errors": "errors",
    "Events": "events",
    "Observations": "observations",
    "Organizations": "organizations",
    "Telemetry": "telemetry",
    "Templates": "templates",
    "Traces": "traces",
    "TracesV2": "traces_v2",
    "Webhooks": "webhooks",
    "Workflows": "workflows",
    "Workspaces": "workspaces",
}


def __getattr__(name: str) -> Any:
    module = _MODULE_OF.get(name)
    if module is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    value = getattr(import_module(f"{__name__}.{module}"), name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted({*globals(), *_MODULE_OF})


__all__ = [
    "Activity",
    "Alerts",
    "Analytics",
    "Apps",
    "AsyncActivity",
    "AsyncAlerts",
    "AsyncAnalytics",
    "AsyncApps",
    "AsyncAudit",
    "AsyncCapabilities",
    "AsyncChannels",
    "AsyncDashboards",
    "AsyncEnvironments",
    "AsyncErrors",
    "AsyncEvents",
    "AsyncObservations",
    "AsyncOrganizations",
    "AsyncTelemetry",
    "AsyncTemplates",
    "AsyncTraces",
    "AsyncTracesV2",
    "AsyncWebhooks",
    "AsyncWorkflows",
    "AsyncWorkspaces",
    "Audit",
    "Capabilities",
    "Channels",
    "Dashboards",
    "Environments",
    "Errors",
    "Events",
    "Observations",
    "Organizations",
    "Telemetry",
    "Templates",
    "Traces",
    "TracesV2",
    "Webhooks",
    "Workflows",
    "Workspaces",
]
