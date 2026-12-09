from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evaluator_run_dto_status import EvaluatorRunDTOStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="EvaluatorRunDTO")


@_attrs_define
class EvaluatorRunDTO:
    """
    Attributes:
        created_at (str):
        input_tokens (int):
        latency_ms (float):
        output_tokens (int):
        status (EvaluatorRunDTOStatus):
        target_key (str):
        error (str | Unset):
        label (str | Unset):
        reasoning (str | Unset):
        score_id (str | Unset):
        session_id (str | Unset):
        span_id (str | Unset):
        trace_id (str | Unset):
        value (float | Unset):
    """

    created_at: str
    input_tokens: int
    latency_ms: float
    output_tokens: int
    status: EvaluatorRunDTOStatus
    target_key: str
    error: str | Unset = UNSET
    label: str | Unset = UNSET
    reasoning: str | Unset = UNSET
    score_id: str | Unset = UNSET
    session_id: str | Unset = UNSET
    span_id: str | Unset = UNSET
    trace_id: str | Unset = UNSET
    value: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        input_tokens = self.input_tokens

        latency_ms = self.latency_ms

        output_tokens = self.output_tokens

        status = self.status.value

        target_key = self.target_key

        error = self.error

        label = self.label

        reasoning = self.reasoning

        score_id = self.score_id

        session_id = self.session_id

        span_id = self.span_id

        trace_id = self.trace_id

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "inputTokens": input_tokens,
                "latencyMs": latency_ms,
                "outputTokens": output_tokens,
                "status": status,
                "targetKey": target_key,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if label is not UNSET:
            field_dict["label"] = label
        if reasoning is not UNSET:
            field_dict["reasoning"] = reasoning
        if score_id is not UNSET:
            field_dict["scoreId"] = score_id
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("createdAt")

        input_tokens = d.pop("inputTokens")

        latency_ms = d.pop("latencyMs")

        output_tokens = d.pop("outputTokens")

        status = EvaluatorRunDTOStatus(d.pop("status"))

        target_key = d.pop("targetKey")

        error = d.pop("error", UNSET)

        label = d.pop("label", UNSET)

        reasoning = d.pop("reasoning", UNSET)

        score_id = d.pop("scoreId", UNSET)

        session_id = d.pop("sessionId", UNSET)

        span_id = d.pop("spanId", UNSET)

        trace_id = d.pop("traceId", UNSET)

        value = d.pop("value", UNSET)

        evaluator_run_dto = cls(
            created_at=created_at,
            input_tokens=input_tokens,
            latency_ms=latency_ms,
            output_tokens=output_tokens,
            status=status,
            target_key=target_key,
            error=error,
            label=label,
            reasoning=reasoning,
            score_id=score_id,
            session_id=session_id,
            span_id=span_id,
            trace_id=trace_id,
            value=value,
        )

        return evaluator_run_dto
