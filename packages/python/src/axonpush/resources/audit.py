"""Generated typed operations facade; regenerate with tools/generate-operations.py."""

from __future__ import annotations
from collections.abc import Mapping
from typing import Any, TYPE_CHECKING
from axonpush._internal.api.models import (
    ListOutputBody2,
    VerifyResult,
)

if TYPE_CHECKING:
    from axonpush.resources._base import AsyncClientProtocol, SyncClientProtocol
from axonpush._internal.api.api.audit_logs import audit_list as _list_op
from axonpush._internal.api.api.audit_logs import audit_verify as _verify_op


class Audit:
    def __init__(self, client: SyncClientProtocol) -> None:
        self._client = client

    def list(self, params: Mapping[str, Any] | None = None) -> ListOutputBody2 | None:
        """List audit log entries."""
        return self._client._invoke(
            _list_op, **{k: v for k, v in (params or {}).items() if v is not None}
        )

    def verify(self) -> VerifyResult | None:
        """Verify the tamper-evident audit hash chain."""
        return self._client._invoke(_verify_op)


class AsyncAudit:
    def __init__(self, client: AsyncClientProtocol) -> None:
        self._client = client

    async def list(self, params: Mapping[str, Any] | None = None) -> ListOutputBody2 | None:
        """List audit log entries."""
        return await self._client._invoke(
            _list_op, **{k: v for k, v in (params or {}).items() if v is not None}
        )

    async def verify(self) -> VerifyResult | None:
        """Verify the tamper-evident audit hash chain."""
        return await self._client._invoke(_verify_op)
