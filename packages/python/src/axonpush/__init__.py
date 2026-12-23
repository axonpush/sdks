"""axonpush: observability for AI agent systems.

The public API is re-exported here and resolved on first use, so importing the
package stays cheap. Helpers under ``axonpush._internal`` are not part of the
supported surface.
"""

from importlib import import_module
from importlib.util import find_spec
from typing import TYPE_CHECKING, Any

from axonpush._version import __version__

if TYPE_CHECKING:
    from axonpush._config import Settings
    from axonpush._internal.api.models import (
        ActivateInputBody1 as ActivateWorkflowInputBody,
        ActivityEntity,
        ActivityObservation as Observation,
        ActivityReceipt as ObservationReceipt,
        ActivityRecord,
        ActivityRevision as WorkspaceRevision,
        ActivityTemplate as WorkspaceTemplate,
        ActivityWorkspace as Workspace,
        ActivityWorkspaceSpec as WorkspaceSpec,
        DeploymentPreviewInputBody,
        FactsInputBody,
        OperationCapabilities,
        RegisterSourceInputBody,
        SourceInputBody,
    )
    from axonpush._observe import ObserveParams
    from axonpush._tracing import TraceContext, current_trace, get_or_create_trace
    from axonpush.client import AsyncAxonPush, AxonPush
    from axonpush.exceptions import (
        APIConnectionError,
        AuthenticationError,
        AxonPushError,
        ForbiddenError,
        NotFoundError,
        RateLimitError,
        RetryableError,
        ServerError,
        ValidationError,
    )
    from axonpush.integrations.sentry import install_sentry
    from axonpush.models import (
        App,
        Channel,
        Environment,
        Event,
        EventBody,
        EventDetails,
        EventType,
        Organization,
        TraceSummary,
        UserOrg,
        WebhookDelivery,
        WebhookEndpoint,
    )
    from axonpush.resources.activity import Activity, AsyncActivity
    from axonpush.resources.alerts import Alerts, AsyncAlerts
    from axonpush.resources.analytics import Analytics, AsyncAnalytics
    from axonpush.resources.apps import Apps, AsyncApps
    from axonpush.resources.audit import AsyncAudit, Audit
    from axonpush.resources.capabilities import (
        AsyncCapabilities,
        Capabilities,
        OperationAvailability,
        operation_availability,
    )
    from axonpush.resources.channels import AsyncChannels, Channels
    from axonpush.resources.environments import AsyncEnvironments, Environments
    from axonpush.resources.errors import AsyncErrors, Errors
    from axonpush.resources.events import AsyncEvents, Events
    from axonpush.resources.observations import AsyncObservations, Observations
    from axonpush.resources.organizations import AsyncOrganizations, Organizations
    from axonpush.resources.templates import AsyncTemplates, Templates
    from axonpush.resources.traces import AsyncTraces, Traces
    from axonpush.resources.traces_v2 import AsyncTracesV2, TracesV2
    from axonpush.resources.webhooks import AsyncWebhooks, Webhooks
    from axonpush.resources.workspaces import AsyncWorkspaces, Workspaces
    from axonpush.telemetry import (
        TelemetryHandle,
        configure_telemetry,
        genai_span,
        record_genai_content,
        record_genai_response,
    )

_EXPORTS: dict[str, tuple[str, ...]] = {
    "axonpush._config": ("Settings",),
    "axonpush._internal.api.models": (
        "ActivateWorkflowInputBody",
        "ActivityEntity",
        "ActivityRecord",
        "DeploymentPreviewInputBody",
        "FactsInputBody",
        "Observation",
        "ObservationReceipt",
        "OperationCapabilities",
        "RegisterSourceInputBody",
        "SourceInputBody",
        "Workspace",
        "WorkspaceRevision",
        "WorkspaceSpec",
        "WorkspaceTemplate",
    ),
    "axonpush._observe": ("ObserveParams",),
    "axonpush._tracing": ("TraceContext", "current_trace", "get_or_create_trace"),
    "axonpush.client": ("AsyncAxonPush", "AxonPush"),
    "axonpush.exceptions": (
        "APIConnectionError",
        "AuthenticationError",
        "AxonPushError",
        "ForbiddenError",
        "NotFoundError",
        "RateLimitError",
        "RetryableError",
        "ServerError",
        "ValidationError",
    ),
    "axonpush.integrations.sentry": ("install_sentry",),
    "axonpush.models": (
        "App",
        "Channel",
        "Environment",
        "Event",
        "EventBody",
        "EventDetails",
        "EventType",
        "Organization",
        "TraceSummary",
        "UserOrg",
        "WebhookDelivery",
        "WebhookEndpoint",
    ),
    "axonpush.resources.activity": ("Activity", "AsyncActivity"),
    "axonpush.resources.alerts": ("Alerts", "AsyncAlerts"),
    "axonpush.resources.analytics": ("Analytics", "AsyncAnalytics"),
    "axonpush.resources.apps": ("Apps", "AsyncApps"),
    "axonpush.resources.audit": ("AsyncAudit", "Audit"),
    "axonpush.resources.capabilities": (
        "AsyncCapabilities",
        "Capabilities",
        "OperationAvailability",
        "operation_availability",
    ),
    "axonpush.resources.channels": ("AsyncChannels", "Channels"),
    "axonpush.resources.environments": ("AsyncEnvironments", "Environments"),
    "axonpush.resources.errors": ("AsyncErrors", "Errors"),
    "axonpush.resources.events": ("AsyncEvents", "Events"),
    "axonpush.resources.observations": ("AsyncObservations", "Observations"),
    "axonpush.resources.organizations": ("AsyncOrganizations", "Organizations"),
    "axonpush.resources.templates": ("AsyncTemplates", "Templates"),
    "axonpush.resources.traces": ("AsyncTraces", "Traces"),
    "axonpush.resources.traces_v2": ("AsyncTracesV2", "TracesV2"),
    "axonpush.resources.webhooks": ("AsyncWebhooks", "Webhooks"),
    "axonpush.resources.workspaces": ("AsyncWorkspaces", "Workspaces"),
}
_RENAMED = {
    "ActivateWorkflowInputBody": "ActivateInputBody1",
    "Observation": "ActivityObservation",
    "ObservationReceipt": "ActivityReceipt",
    "Workspace": "ActivityWorkspace",
    "WorkspaceRevision": "ActivityRevision",
    "WorkspaceSpec": "ActivityWorkspaceSpec",
    "WorkspaceTemplate": "ActivityTemplate",
}
_TELEMETRY = (
    "TelemetryHandle",
    "configure_telemetry",
    "genai_span",
    "record_genai_content",
    "record_genai_response",
)
_SUBMODULES = frozenset(
    {"client", "exceptions", "integrations", "models", "request_context", "resources", "telemetry"}
)
_MODULE_OF = {name: module for module, names in _EXPORTS.items() for name in names}


def _telemetry_installed() -> bool:
    try:
        return (
            find_spec("opentelemetry.sdk") is not None
            and find_spec("opentelemetry.exporter.otlp.proto.http") is not None
        )
    except ImportError:
        return False


def __getattr__(name: str) -> Any:
    if name in _SUBMODULES or name in _TELEMETRY:
        try:
            module = import_module(f"{__name__}.{name if name in _SUBMODULES else 'telemetry'}")
        except ImportError as exc:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}: {exc}") from exc
        return module if name in _SUBMODULES else getattr(module, name)
    source = _MODULE_OF.get(name)
    if source is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    value = getattr(import_module(source), _RENAMED.get(name, name))
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted({*globals(), *__all__, *_SUBMODULES})


__all__ = [
    "APIConnectionError",
    "ActivateWorkflowInputBody",
    "Activity",
    "ActivityEntity",
    "ActivityRecord",
    "Alerts",
    "Analytics",
    "App",
    "Apps",
    "AsyncActivity",
    "AsyncAlerts",
    "AsyncAnalytics",
    "AsyncApps",
    "AsyncAudit",
    "AsyncAxonPush",
    "AsyncCapabilities",
    "AsyncChannels",
    "AsyncEnvironments",
    "AsyncErrors",
    "AsyncEvents",
    "AsyncObservations",
    "AsyncOrganizations",
    "AsyncTemplates",
    "AsyncTraces",
    "AsyncTracesV2",
    "AsyncWebhooks",
    "AsyncWorkspaces",
    "Audit",
    "AuthenticationError",
    "AxonPush",
    "AxonPushError",
    "Capabilities",
    "Channel",
    "Channels",
    "DeploymentPreviewInputBody",
    "Environment",
    "Environments",
    "Errors",
    "Event",
    "EventBody",
    "EventDetails",
    "EventType",
    "Events",
    "FactsInputBody",
    "ForbiddenError",
    "NotFoundError",
    "Observation",
    "ObservationReceipt",
    "Observations",
    "ObserveParams",
    "OperationAvailability",
    "OperationCapabilities",
    "Organization",
    "Organizations",
    "RateLimitError",
    "RegisterSourceInputBody",
    "RetryableError",
    "ServerError",
    "Settings",
    "SourceInputBody",
    "Templates",
    "TraceContext",
    "TraceSummary",
    "Traces",
    "TracesV2",
    "UserOrg",
    "ValidationError",
    "WebhookDelivery",
    "WebhookEndpoint",
    "Webhooks",
    "Workspace",
    "WorkspaceRevision",
    "WorkspaceSpec",
    "WorkspaceTemplate",
    "Workspaces",
    "__version__",
    "current_trace",
    "get_or_create_trace",
    "install_sentry",
    "operation_availability",
]

if _telemetry_installed():
    __all__ += [
        "TelemetryHandle",
        "configure_telemetry",
        "genai_span",
        "record_genai_content",
        "record_genai_response",
    ]
