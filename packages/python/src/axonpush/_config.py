"""Settings model for the AxonPush SDK.

Wraps configuration into a frozen pydantic v2 model that reads defaults from
environment variables (``AXONPUSH_*``). Constructor kwargs override env vars.
"""

from __future__ import annotations

from typing import Annotated

from pydantic import Field, HttpUrl, SecretStr, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    """Effective configuration for an :class:`~axonpush.client.AxonPush` client.

    Fields default to the matching ``AXONPUSH_*`` environment variable when
    one is set, otherwise to the values shown below. Constructor kwargs win
    over environment variables.

    Attributes:
        api_key: API key (``AXONPUSH_API_KEY``). Wrapped in
            :class:`~pydantic.SecretStr` so it never appears in
            ``repr()`` output.
        tenant_id: Tenant / organisation id (``AXONPUSH_TENANT_ID``).
        base_url: Backend base URL (``AXONPUSH_BASE_URL``). Defaults to
            ``https://api.axonpush.xyz``.
        environment: Logical environment name, propagated as
            ``X-Axonpush-Environment`` (``AXONPUSH_ENVIRONMENT``).
        timeout: Total invocation timeout in seconds, including retries (``AXONPUSH_TIMEOUT``).
        max_retries: Maximum number of automatic retries for retryable
            failures (``AXONPUSH_MAX_RETRIES``).
        fail_open: When true (the default), a telemetry write that fails for
            any reason is logged and returns ``None``, so observability never
            crashes the host application. Reads and management calls always
            raise. Set ``False`` (``AXONPUSH_FAIL_OPEN=false``) to make
            telemetry writes raise too.
        redact_keys: Extra key names whose values are masked before
            telemetry leaves the process (``AXONPUSH_REDACT_KEYS``,
            comma-separated). Credentials are always masked; nothing else
            is dropped or truncated.
    """

    api_key: SecretStr | None = None
    tenant_id: str | None = None
    base_url: HttpUrl = HttpUrl("https://api.axonpush.xyz")
    environment: str | None = None
    timeout: float = Field(default=30.0, gt=0, allow_inf_nan=False)
    max_retries: int = Field(default=3, ge=0)
    fail_open: bool = True
    redact_keys: Annotated[list[str], NoDecode] = Field(default_factory=list)

    @field_validator("redact_keys", mode="before")
    @classmethod
    def _parse_redact_keys(cls, value: object) -> object:
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    model_config = SettingsConfigDict(
        env_prefix="AXONPUSH_",
        frozen=True,
        extra="ignore",
        case_sensitive=False,
    )


__all__ = ["Settings"]
