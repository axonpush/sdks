from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.replay_dto_status import ReplayDTOStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recorded_output import RecordedOutput
    from ..models.replay_comparison import ReplayComparison
    from ..models.replay_completion import ReplayCompletion
    from ..models.replay_request import ReplayRequest


T = TypeVar("T", bound="ReplayDTO")


@_attrs_define
class ReplayDTO:
    """
    Attributes:
        created_at (str):
        created_by (str):
        credential_id (str):
        id (str):
        model (str):
        original (RecordedOutput):
        provider (str):
        request (ReplayRequest):
        source_event_id (str):
        span_id (str):
        status (ReplayDTOStatus):
        trace_id (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        comparison (ReplayComparison | Unset):
        error (str | Unset):
        result (ReplayCompletion | Unset):
    """

    created_at: str
    created_by: str
    credential_id: str
    id: str
    model: str
    original: RecordedOutput
    provider: str
    request: ReplayRequest
    source_event_id: str
    span_id: str
    status: ReplayDTOStatus
    trace_id: str
    schema: str | Unset = UNSET
    comparison: ReplayComparison | Unset = UNSET
    error: str | Unset = UNSET
    result: ReplayCompletion | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.recorded_output import RecordedOutput
        from ..models.replay_comparison import ReplayComparison
        from ..models.replay_completion import ReplayCompletion
        from ..models.replay_request import ReplayRequest

        created_at = self.created_at

        created_by = self.created_by

        credential_id = self.credential_id

        id = self.id

        model = self.model

        original = self.original.to_dict()

        provider = self.provider

        request = self.request.to_dict()

        source_event_id = self.source_event_id

        span_id = self.span_id

        status = self.status.value

        trace_id = self.trace_id

        schema = self.schema

        comparison: dict[str, Any] | Unset = UNSET
        if not isinstance(self.comparison, Unset):
            comparison = self.comparison.to_dict()

        error = self.error

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "createdBy": created_by,
                "credentialId": credential_id,
                "id": id,
                "model": model,
                "original": original,
                "provider": provider,
                "request": request,
                "sourceEventId": source_event_id,
                "spanId": span_id,
                "status": status,
                "traceId": trace_id,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if comparison is not UNSET:
            field_dict["comparison"] = comparison
        if error is not UNSET:
            field_dict["error"] = error
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recorded_output import RecordedOutput
        from ..models.replay_comparison import ReplayComparison
        from ..models.replay_completion import ReplayCompletion
        from ..models.replay_request import ReplayRequest

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        created_by = d.pop("createdBy")

        credential_id = d.pop("credentialId")

        id = d.pop("id")

        model = d.pop("model")

        original = RecordedOutput.from_dict(d.pop("original"))

        provider = d.pop("provider")

        request = ReplayRequest.from_dict(d.pop("request"))

        source_event_id = d.pop("sourceEventId")

        span_id = d.pop("spanId")

        status = ReplayDTOStatus(d.pop("status"))

        trace_id = d.pop("traceId")

        schema = d.pop("$schema", UNSET)

        _comparison = d.pop("comparison", UNSET)
        comparison: ReplayComparison | Unset
        if isinstance(_comparison, Unset):
            comparison = UNSET
        else:
            comparison = ReplayComparison.from_dict(_comparison)

        error = d.pop("error", UNSET)

        _result = d.pop("result", UNSET)
        result: ReplayCompletion | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = ReplayCompletion.from_dict(_result)

        replay_dto = cls(
            created_at=created_at,
            created_by=created_by,
            credential_id=credential_id,
            id=id,
            model=model,
            original=original,
            provider=provider,
            request=request,
            source_event_id=source_event_id,
            span_id=span_id,
            status=status,
            trace_id=trace_id,
            schema=schema,
            comparison=comparison,
            error=error,
            result=result,
        )

        return replay_dto
