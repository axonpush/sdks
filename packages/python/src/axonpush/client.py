"""Public facade for the axonpush SDK.

Provides :class:`AxonPush` (synchronous) and :class:`AsyncAxonPush`
(asynchronous) clients. Both expose lazily-loaded resource accessors and a
single ``_invoke`` chokepoint that all resource modules route through, so
retries, fail-open semantics and request-id propagation stay in one place.

:class:`AsyncAxonPush` rebuilds its underlying ``httpx.AsyncClient`` when
the running event loop changes. ``httpx.AsyncClient`` binds locks and
connection pools to the loop where its first request runs; a single
process that drives multiple ``asyncio.run(...)`` calls in sequence (the
common Lambda / SQS-worker / Celery-eventlet pattern) gets a fresh loop
each time, and the client from a closed loop will hang on its first
request to a tear-down event. The fix is to detect the loop change and
rebuild lazily — see :meth:`AsyncAxonPush._get_client`.
"""

from __future__ import annotations

import asyncio
import warnings
from collections.abc import Mapping, Sequence
from datetime import datetime
from typing import TYPE_CHECKING, Any, Callable, TypeVar, cast
from weakref import WeakSet

from pydantic import HttpUrl, SecretStr

from axonpush._config import Settings
from axonpush._internal.transport import (
    build_async_client,
    build_sync_client,
    call_with_retries_async,
    call_with_retries_sync,
    environment_header,
    raw_ingest,
)
from axonpush._failures import _log_publish_failure
from axonpush._observe import (
    ObserveParams,
    identify_body,
    merge_reports,
    observation_batches,
)
from axonpush._redaction import mask_credentials
from axonpush.request_context import observation as context_observation

if TYPE_CHECKING:
    import httpx

    from axonpush.integrations._publisher import AsyncBackgroundPublisher, BackgroundPublisher
    from axonpush.request_context import RequestScope
    from axonpush.resources.workflows import Workflows, AsyncWorkflows
    from axonpush._internal.api.client import AuthenticatedClient
    from axonpush._internal.api.models import ActivityIngestReport, IdentifyOutputBody
    from axonpush.resources.audit import Audit, AsyncAudit
    from axonpush.resources.workspaces import Workspaces, AsyncWorkspaces
    from axonpush.resources.templates import Templates, AsyncTemplates
    from axonpush.resources.dashboards import Dashboards, AsyncDashboards
    from axonpush.resources.observations import Observations, AsyncObservations
    from axonpush.resources.activity import Activity, AsyncActivity
    from axonpush.resources.telemetry import Telemetry, AsyncTelemetry


R = TypeVar("R")

_TELEMETRY_WRITES = frozenset(
    {
        "create_event",
        "create_event_batch",
        "observations_accept",
        "activity_identify",
    }
)


def _record_count(body: Any) -> int:
    observations = getattr(body, "observations", None)
    return len(observations) if isinstance(observations, list) and observations else 1


def _op_name(op: Any) -> str:
    return str(getattr(op, "__name__", "")).rsplit(".", 1)[-1]


def _is_idempotent(op: Any, body: Any) -> bool:
    """Whether the server deduplicates a repeat of this write."""
    name = _op_name(op)
    if name == "create_event":
        return bool(getattr(body, "dedup_key", None))
    if name == "observations_accept":
        observations = getattr(body, "observations", None)
        return (
            isinstance(observations, list)
            and bool(observations)
            and all(getattr(item, "source_event_id", None) for item in observations)
        )
    return False


def _warn_ignored(**arguments: object) -> None:
    for name, value in arguments.items():
        if value is not None:
            warnings.warn(
                f"{name} is ignored and will be removed: telemetry is sent in full with "
                "credentials masked. Use redact_keys to mask more keys.",
                DeprecationWarning,
                stacklevel=3,
            )


def _build_settings(
    *,
    api_key: str | SecretStr | None,
    tenant_id: str | None,
    base_url: str | HttpUrl | None,
    environment: str | None,
    timeout: float | None,
    max_retries: int | None,
    fail_open: bool | None,
    redact_keys: list[str] | None,
) -> Settings:
    base = Settings()
    overrides: dict[str, Any] = {}
    if api_key is not None:
        overrides["api_key"] = api_key if isinstance(api_key, SecretStr) else SecretStr(api_key)
    if tenant_id is not None:
        overrides["tenant_id"] = tenant_id
    if base_url is not None:
        overrides["base_url"] = (
            base_url if isinstance(base_url, HttpUrl) else HttpUrl(str(base_url))
        )
    if environment is not None:
        overrides["environment"] = environment
    if timeout is not None:
        overrides["timeout"] = timeout
    if max_retries is not None:
        overrides["max_retries"] = max_retries
    if fail_open is not None:
        overrides["fail_open"] = fail_open
    if redact_keys is not None:
        overrides["redact_keys"] = redact_keys
    if not overrides:
        return base
    return base.model_copy(update=overrides)


class AxonPush:
    """Synchronous AxonPush client.

    Args:
        api_key: API key. Falls back to ``AXONPUSH_API_KEY``.
        tenant_id: Tenant id. Falls back to ``AXONPUSH_TENANT_ID``.
        base_url: Backend base URL. Falls back to ``AXONPUSH_BASE_URL``.
        environment: Logical environment label (sent as
            ``X-Axonpush-Environment``). Falls back to
            ``AXONPUSH_ENVIRONMENT``.
        timeout: Total invocation timeout in seconds, including retries. Falls back to
            ``AXONPUSH_TIMEOUT``.
        max_retries: Number of retry attempts on retryable failures. Falls
            back to ``AXONPUSH_MAX_RETRIES``.
        fail_open: When true (the default), a telemetry write (publishing
            events, observations and identify) that fails for any reason is
            logged and returns ``None``, so observability never crashes the
            host application. Workflow facts, reads and management calls
            always raise. Pass ``False`` to make telemetry writes raise too. Falls
            back to ``AXONPUSH_FAIL_OPEN``.
        redact_keys: Extra key names to mask. Falls back to
            ``AXONPUSH_REDACT_KEYS``.
        http_client: Your own ``httpx.Client`` (``httpx.AsyncClient`` for
            :class:`AsyncAxonPush`), for a proxy, custom TLS or a shared pool.
            It keeps its own hooks and transport, is not modified, and is never
            closed by the SDK. Requests stay bounded by ``timeout``.
        content_capture_mode: Deprecated and ignored.
        max_content_length: Deprecated and ignored.

    Example::

        with AxonPush(api_key="ak_...", tenant_id="org_...") as client:
            client.events.publish(...)
    """

    def __init__(
        self,
        *,
        api_key: str | SecretStr | None = None,
        tenant_id: str | None = None,
        base_url: str | HttpUrl | None = None,
        environment: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
        fail_open: bool | None = None,
        redact_keys: list[str] | None = None,
        http_client: httpx.Client | None = None,
        content_capture_mode: str | None = None,
        max_content_length: int | None = None,
    ) -> None:
        _warn_ignored(
            content_capture_mode=content_capture_mode, max_content_length=max_content_length
        )
        self._settings = _build_settings(
            api_key=api_key,
            tenant_id=tenant_id,
            base_url=base_url,
            environment=environment,
            timeout=timeout,
            max_retries=max_retries,
            fail_open=fail_open,
            redact_keys=redact_keys,
        )
        self._client: AuthenticatedClient = build_sync_client(self._settings, http_client)
        self._publishers: WeakSet[BackgroundPublisher] = WeakSet()
        self._closed = False

    @property
    def environment(self) -> str | None:
        """Return the configured environment label, or ``None`` if unset."""
        return self._settings.environment

    @property
    def fail_open(self) -> bool:
        """Whether a failed telemetry write is logged instead of raised."""
        return self._settings.fail_open

    @property
    def settings(self) -> Settings:
        """The frozen :class:`Settings` powering this client."""
        return self._settings

    @property
    def http(self) -> "AuthenticatedClient":
        """The underlying generated HTTP client (for resource modules)."""
        return self._client

    def _redact_telemetry(self, value: Any) -> Any:
        """Mask credentials before telemetry leaves the process."""
        return mask_credentials(value, self._settings.redact_keys)

    def _invoke(
        self,
        op: Any,
        *,
        _coerce: Callable[[Any], R] | None = None,
        **kwargs: Any,
    ) -> Any:
        """Call ``op.sync_detailed`` through the retry layer.

        Args:
            op: The generated operation module to invoke.
            _coerce: Optional transform applied to ``response.parsed``
                before returning.
            **kwargs: Keyword args forwarded to ``op.sync_detailed``.

        Returns:
            The parsed response (optionally coerced), or ``None`` when a
            telemetry write failed and ``fail_open`` is true. That failure is
            logged on the ``axonpush.publisher`` logger.

        Raises:
            AxonPushError: When a read or management call fails, or a
                telemetry write fails and ``fail_open`` is false.
        """
        try:
            response = call_with_retries_sync(
                op,
                client=self._client,
                max_retries=self._settings.max_retries,
                timeout=self._settings.timeout,
                retry_safe=_is_idempotent(op, kwargs.get("body")),
                **kwargs,
            )
        except Exception as exc:
            if self._settings.fail_open and _op_name(op) in _TELEMETRY_WRITES:
                _log_publish_failure(exc, _record_count(kwargs.get("body")))
                return None
            raise
        parsed = getattr(response, "parsed", response)
        if _coerce is not None and parsed is not None:
            return _coerce(parsed)
        return parsed

    def _send_events(self, path: str, content: bytes, environment: str | None) -> Any:
        """Post encoded events once, raising on failure. The publisher owns retries."""
        with environment_header(environment):
            return call_with_retries_sync(
                raw_ingest,
                client=self._client,
                max_retries=0,
                timeout=self._settings.timeout,
                path=path,
                content=content,
            )

    def observe(
        self,
        workspace_id: str,
        event: str,
        *,
        refs: Mapping[str, str] | None = None,
        attributes: Mapping[str, Any] | None = None,
        occurred_at: str | datetime | None = None,
        source_event_id: str | None = None,
        trace_id: str | None = None,
        span_id: str | None = None,
        environment: str | None = None,
        snapshot: bool | None = None,
        source: Mapping[str, Any] | None = None,
    ) -> ActivityIngestReport | None:
        """Send one observation to a workspace.

        Fills in ``schema_version``, a UUID ``source_event_id`` and an ISO
        ``occurred_at`` when absent, and the bound trace id when there is one.
        Attribute keys the workspace has not declared are dropped by the
        server and listed in the report's ``dropped``. Nothing is sent unless
        this is called. Returns ``None`` when the write failed and
        ``fail_open`` is on.
        """
        params: ObserveParams = {"event": event}
        for key, value in (
            ("refs", refs),
            ("attributes", attributes),
            ("occurred_at", occurred_at),
            ("source_event_id", source_event_id),
            ("trace_id", trace_id),
            ("span_id", span_id),
            ("environment", environment),
            ("snapshot", snapshot),
            ("source", source),
        ):
            if value is not None:
                params[key] = value  # type: ignore[literal-required]
        return self.observe_many(workspace_id, [params])

    def observe_many(
        self, workspace_id: str, observations: Sequence[ObserveParams]
    ) -> ActivityIngestReport | None:
        """Send several observations, in batches of 100, and merge the reports."""
        reports = []
        for body in observation_batches(
            [context_observation(self, workspace_id, o) for o in observations],
            environment=self._settings.environment,
            redact=self._redact_telemetry,
        ):
            report = self.observations.accept(workspace_id, body)
            if report is not None:
                reports.append(report)
        return merge_reports(reports)

    def with_context(self, **context: Any) -> RequestScope:
        """Bind customer identity for one request. Use with/async with; no profile update is sent."""
        from axonpush.request_context import RequestScope

        return RequestScope(self, **context)

    def identify(
        self, workspace_id: str, entity: str, id: str, traits: Mapping[str, Any]
    ) -> IdentifyOutputBody | None:
        """Attach profile traits to an entity.

        Traits must be keys in the entity's declared ``profile``. They merge
        with what is stored; a ``None`` value deletes that trait. Undeclared
        keys come back in ``dropped``.
        """
        return self.activity.identify(
            workspace_id, identify_body(entity, id, traits, redact=self._redact_telemetry)
        )

    def group(
        self, workspace_id: str, entity: str, id: str, traits: Mapping[str, Any]
    ) -> IdentifyOutputBody | None:
        """Same as :meth:`identify`; reads better for entities such as ``company``."""
        return self.identify(workspace_id, entity, id, traits)

    def close(self) -> None:
        """Send what integrations have queued, then close the HTTP client. Idempotent.

        Background publishers built on this client are closed with it. They share
        one budget, the longest ``shutdown_timeout`` among them (2 seconds by
        default), and what is left after it is counted and logged.
        """
        if self._closed:
            return
        try:
            if self._publishers:
                from axonpush.integrations._publisher import close_publishers

                close_publishers(self._publishers, with_client=True)
        finally:
            self._client.get_httpx_client().close()
            self._closed = True

    def __enter__(self) -> "AxonPush":
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def _resource(self, module_name: str, class_name: str) -> Any:
        import importlib

        module = importlib.import_module(f"axonpush.resources.{module_name}")
        return getattr(module, class_name)(self)

    @property
    def audit(self) -> Audit:
        """Log of admin actions and its integrity check (lazy import)."""
        return cast("Audit", self._resource("audit", "Audit"))

    @property
    def workspaces(self) -> Workspaces:
        """Typed workspaces operations (lazy import)."""
        return cast("Workspaces", self._resource("workspaces", "Workspaces"))

    @property
    def workflows(self) -> Workflows:
        """Contracts and verification; stored receipts do not mean verified."""
        return cast("Workflows", self._resource("workflows", "Workflows"))

    @property
    def templates(self) -> Templates:
        """Typed templates operations (lazy import)."""
        return cast("Templates", self._resource("templates", "Templates"))

    @property
    def dashboards(self) -> Dashboards:
        """Typed dashboards operations (lazy import)."""
        return cast("Dashboards", self._resource("dashboards", "Dashboards"))

    @property
    def observations(self) -> Observations:
        """Typed observations operations (lazy import)."""
        return cast("Observations", self._resource("observations", "Observations"))

    @property
    def telemetry(self) -> Telemetry:
        """Session timelines, audited content and subject erasure."""
        return cast("Telemetry", self._resource("telemetry", "Telemetry"))

    @property
    def activity(self) -> Activity:
        """Typed activity operations (lazy import)."""
        return cast("Activity", self._resource("activity", "Activity"))

    @property
    def events(self) -> Any:
        """Events resource accessor (lazy import)."""
        return self._resource("events", "Events")

    @property
    def channels(self) -> Any:
        """Channels resource accessor (lazy import)."""
        return self._resource("channels", "Channels")

    @property
    def apps(self) -> Any:
        """Apps resource accessor (lazy import)."""
        return self._resource("apps", "Apps")

    @property
    def environments(self) -> Any:
        """Environments resource accessor (lazy import)."""
        return self._resource("environments", "Environments")

    @property
    def webhooks(self) -> Any:
        """Webhooks resource accessor (lazy import)."""
        return self._resource("webhooks", "Webhooks")

    @property
    def organizations(self) -> Any:
        """Organizations resource accessor (lazy import)."""
        return self._resource("organizations", "Organizations")

    @property
    def alerts(self) -> Any:
        """Alert rules over metric thresholds. Lazy import."""
        return self._resource("alerts", "Alerts")

    @property
    def analytics(self) -> Any:
        """Timeseries and breakdowns. Lazy import."""
        return self._resource("analytics", "Analytics")

    @property
    def capabilities(self) -> Any:
        """Server capabilities (flags, scopes, license). Lazy import."""
        return self._resource("capabilities", "Capabilities")

    @property
    def traces(self) -> Any:
        """List and fetch traces. Lazy import."""
        return self._resource("traces", "Traces")

    @property
    def traces_v2(self) -> Any:
        """Deprecated alias for :attr:`traces`. Lazy import."""
        return self._resource("traces", "Traces")

    @property
    def errors(self) -> Any:
        """Error issues and triage. Lazy import."""
        return self._resource("errors", "Errors")


class AsyncAxonPush:
    """Asynchronous AxonPush client.

    Mirrors :class:`AxonPush` exactly; resource accessors return ``Async*``
    classes and :meth:`close` is a coroutine.
    """

    def __init__(
        self,
        *,
        api_key: str | SecretStr | None = None,
        tenant_id: str | None = None,
        base_url: str | HttpUrl | None = None,
        environment: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
        fail_open: bool | None = None,
        redact_keys: list[str] | None = None,
        http_client: httpx.AsyncClient | None = None,
        content_capture_mode: str | None = None,
        max_content_length: int | None = None,
    ) -> None:
        _warn_ignored(
            content_capture_mode=content_capture_mode, max_content_length=max_content_length
        )
        self._settings = _build_settings(
            api_key=api_key,
            tenant_id=tenant_id,
            base_url=base_url,
            environment=environment,
            timeout=timeout,
            max_retries=max_retries,
            fail_open=fail_open,
            redact_keys=redact_keys,
        )
        self._http_client = http_client
        self._client: AuthenticatedClient | None = None
        # Reference to the asyncio loop the cached _client is bound to. We
        # compare with `is` not `id()` because Python may reuse a closed
        # loop's id() for a freshly-created loop in the same process — the
        # exact case this fix is here to handle. Holding a strong ref is
        # safe: we always overwrite it, so at most one loop is retained.
        self._client_loop: Any = None
        self._publishers: WeakSet[AsyncBackgroundPublisher] = WeakSet()
        self._closed = False

    def _get_client(self) -> "AuthenticatedClient":
        """Return an ``AuthenticatedClient`` bound to the current running loop.

        ``httpx.AsyncClient`` pins its connection pool and a few asyncio
        primitives to the loop where its first request runs. In serverless
        and worker patterns that drive each task with ``asyncio.run(...)``,
        the loop that the previous client bound to has already been closed
        by the time the next ``asyncio.run`` starts; using the cached
        client stalls on closed-loop primitives. This method tracks the
        loop the cached client was built on and rebuilds whenever the
        running loop is a different object.

        The previous client's httpx pool is dropped without ``aclose()``
        (the prior loop is closed; awaiting on it would raise). The OS
        reclaims the sockets when the references go away — Lambda and
        worker loops are short-lived, so the leaked sockets don't
        accumulate in practice.
        """
        try:
            current_loop = asyncio.get_running_loop()
        except RuntimeError:
            current_loop = None
        if self._client is not None and (
            self._client_loop is current_loop or self._http_client is not None
        ):
            return self._client
        self._client = build_async_client(self._settings, self._http_client)
        self._client_loop = current_loop
        return self._client

    @property
    def environment(self) -> str | None:
        """Return the configured environment label, or ``None`` if unset."""
        return self._settings.environment

    @property
    def fail_open(self) -> bool:
        """Whether a failed telemetry write is logged instead of raised."""
        return self._settings.fail_open

    @property
    def settings(self) -> Settings:
        """The frozen :class:`Settings` powering this client."""
        return self._settings

    @property
    def http(self) -> "AuthenticatedClient":
        """The underlying generated HTTP client (for resource modules)."""
        return self._get_client()

    def _redact_telemetry(self, value: Any) -> Any:
        """Mask credentials before telemetry leaves the process."""
        return mask_credentials(value, self._settings.redact_keys)

    async def _invoke(
        self,
        op: Any,
        *,
        _coerce: Callable[[Any], R] | None = None,
        **kwargs: Any,
    ) -> Any:
        """Call ``op.asyncio_detailed`` through the retry layer.

        See :meth:`AxonPush._invoke` for behaviour.
        """
        client = self._get_client()
        try:
            response = await call_with_retries_async(
                op,
                client=client,
                max_retries=self._settings.max_retries,
                timeout=self._settings.timeout,
                retry_safe=_is_idempotent(op, kwargs.get("body")),
                **kwargs,
            )
        except Exception as exc:
            if self._settings.fail_open and _op_name(op) in _TELEMETRY_WRITES:
                _log_publish_failure(exc, _record_count(kwargs.get("body")))
                return None
            raise
        parsed = getattr(response, "parsed", response)
        if _coerce is not None and parsed is not None:
            return _coerce(parsed)
        return parsed

    async def _send_events(self, path: str, content: bytes, environment: str | None) -> Any:
        """Post encoded events once, raising on failure. The publisher owns retries."""
        with environment_header(environment):
            return await call_with_retries_async(
                raw_ingest,
                client=self._get_client(),
                max_retries=0,
                timeout=self._settings.timeout,
                path=path,
                content=content,
            )

    def _sync_twin(self) -> AxonPush:
        """A synchronous client with the same settings, for work off the event loop."""
        twin = AxonPush.__new__(AxonPush)
        twin._settings = self._settings
        twin._client = build_sync_client(self._settings)
        twin._publishers = WeakSet()
        twin._closed = False
        return twin

    async def observe(
        self,
        workspace_id: str,
        event: str,
        *,
        refs: Mapping[str, str] | None = None,
        attributes: Mapping[str, Any] | None = None,
        occurred_at: str | datetime | None = None,
        source_event_id: str | None = None,
        trace_id: str | None = None,
        span_id: str | None = None,
        environment: str | None = None,
        snapshot: bool | None = None,
        source: Mapping[str, Any] | None = None,
    ) -> ActivityIngestReport | None:
        """Send one observation to a workspace.

        Fills in ``schema_version``, a UUID ``source_event_id`` and an ISO
        ``occurred_at`` when absent, and the bound trace id when there is one.
        Attribute keys the workspace has not declared are dropped by the
        server and listed in the report's ``dropped``. Nothing is sent unless
        this is called. Returns ``None`` when the write failed and
        ``fail_open`` is on.
        """
        params: ObserveParams = {"event": event}
        for key, value in (
            ("refs", refs),
            ("attributes", attributes),
            ("occurred_at", occurred_at),
            ("source_event_id", source_event_id),
            ("trace_id", trace_id),
            ("span_id", span_id),
            ("environment", environment),
            ("snapshot", snapshot),
            ("source", source),
        ):
            if value is not None:
                params[key] = value  # type: ignore[literal-required]
        return await self.observe_many(workspace_id, [params])

    async def observe_many(
        self, workspace_id: str, observations: Sequence[ObserveParams]
    ) -> ActivityIngestReport | None:
        """Send several observations, in batches of 100, and merge the reports."""
        reports = []
        for body in observation_batches(
            [context_observation(self, workspace_id, o) for o in observations],
            environment=self._settings.environment,
            redact=self._redact_telemetry,
        ):
            report = await self.observations.accept(workspace_id, body)
            if report is not None:
                reports.append(report)
        return merge_reports(reports)

    def with_context(self, **context: Any) -> RequestScope:
        """Bind customer identity for one request. Use with/async with; no profile update is sent."""
        from axonpush.request_context import RequestScope

        return RequestScope(self, **context)

    async def identify(
        self, workspace_id: str, entity: str, id: str, traits: Mapping[str, Any]
    ) -> IdentifyOutputBody | None:
        """Attach profile traits to an entity.

        Traits must be keys in the entity's declared ``profile``. They merge
        with what is stored; a ``None`` value deletes that trait. Undeclared
        keys come back in ``dropped``.
        """
        return await self.activity.identify(
            workspace_id, identify_body(entity, id, traits, redact=self._redact_telemetry)
        )

    async def group(
        self, workspace_id: str, entity: str, id: str, traits: Mapping[str, Any]
    ) -> IdentifyOutputBody | None:
        """Same as :meth:`identify`; reads better for entities such as ``company``."""
        return await self.identify(workspace_id, entity, id, traits)

    async def close(self) -> None:
        """Send what integrations have queued, then close the HTTP client. Idempotent.

        Async publishers built on this client are closed with it, within 2 seconds.
        Only closes the client bound to the current running loop (if any).
        Clients bound to closed loops are unreachable; their sockets are
        reclaimed by GC.
        """
        if self._closed:
            return
        try:
            await asyncio.gather(*(pub._close_with_client() for pub in list(self._publishers)))
        finally:
            await self._close_http()
            self._closed = True

    async def _close_http(self) -> None:
        client = self._client
        try:
            current_loop = asyncio.get_running_loop()
        except RuntimeError:
            current_loop = None
        if client is not None and self._client_loop is current_loop:
            try:
                await client.get_async_httpx_client().aclose()
            except RuntimeError:
                # Loop already mid-shutdown; best-effort.
                pass
            self._client = None
            self._client_loop = None

    aclose = close

    async def __aenter__(self) -> "AsyncAxonPush":
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    def _resource(self, module_name: str, class_name: str) -> Any:
        import importlib

        module = importlib.import_module(f"axonpush.resources.{module_name}")
        return getattr(module, class_name)(self)

    @property
    def audit(self) -> AsyncAudit:
        """Log of admin actions and its integrity check (lazy import)."""
        return cast("AsyncAudit", self._resource("audit", "AsyncAudit"))

    @property
    def workspaces(self) -> AsyncWorkspaces:
        """Typed workspaces operations (lazy import)."""
        return cast("AsyncWorkspaces", self._resource("workspaces", "AsyncWorkspaces"))

    @property
    def workflows(self) -> AsyncWorkflows:
        """Contracts and verification; stored receipts do not mean verified."""
        return cast("AsyncWorkflows", self._resource("workflows", "AsyncWorkflows"))

    @property
    def templates(self) -> AsyncTemplates:
        """Typed templates operations (lazy import)."""
        return cast("AsyncTemplates", self._resource("templates", "AsyncTemplates"))

    @property
    def dashboards(self) -> AsyncDashboards:
        """Typed dashboards operations (lazy import)."""
        return cast("AsyncDashboards", self._resource("dashboards", "AsyncDashboards"))

    @property
    def observations(self) -> AsyncObservations:
        """Typed observations operations (lazy import)."""
        return cast("AsyncObservations", self._resource("observations", "AsyncObservations"))

    @property
    def telemetry(self) -> AsyncTelemetry:
        """Session timelines, audited content and subject erasure."""
        return cast("AsyncTelemetry", self._resource("telemetry", "AsyncTelemetry"))

    @property
    def activity(self) -> AsyncActivity:
        """Typed activity operations (lazy import)."""
        return cast("AsyncActivity", self._resource("activity", "AsyncActivity"))

    @property
    def events(self) -> Any:
        """Events resource accessor (lazy import)."""
        return self._resource("events", "AsyncEvents")

    @property
    def channels(self) -> Any:
        """Channels resource accessor (lazy import)."""
        return self._resource("channels", "AsyncChannels")

    @property
    def apps(self) -> Any:
        """Apps resource accessor (lazy import)."""
        return self._resource("apps", "AsyncApps")

    @property
    def environments(self) -> Any:
        """Environments resource accessor (lazy import)."""
        return self._resource("environments", "AsyncEnvironments")

    @property
    def webhooks(self) -> Any:
        """Webhooks resource accessor (lazy import)."""
        return self._resource("webhooks", "AsyncWebhooks")

    @property
    def organizations(self) -> Any:
        """Organizations resource accessor (lazy import)."""
        return self._resource("organizations", "AsyncOrganizations")

    @property
    def alerts(self) -> Any:
        """Alert rules over metric thresholds. Lazy import."""
        return self._resource("alerts", "AsyncAlerts")

    @property
    def analytics(self) -> Any:
        """Timeseries and breakdowns. Lazy import."""
        return self._resource("analytics", "AsyncAnalytics")

    @property
    def capabilities(self) -> Any:
        """Server capabilities (flags, scopes, license). Lazy import."""
        return self._resource("capabilities", "AsyncCapabilities")

    @property
    def traces(self) -> Any:
        """List and fetch traces. Lazy import."""
        return self._resource("traces", "AsyncTraces")

    @property
    def traces_v2(self) -> Any:
        """Deprecated alias for :attr:`traces`. Lazy import."""
        return self._resource("traces", "AsyncTraces")

    @property
    def errors(self) -> Any:
        """Error issues and triage. Lazy import."""
        return self._resource("errors", "AsyncErrors")


__all__ = ["AsyncAxonPush", "AxonPush"]
