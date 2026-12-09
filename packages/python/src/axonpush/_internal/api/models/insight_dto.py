from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.insight_dto_kind import InsightDTOKind
from ..models.insight_dto_severity import InsightDTOSeverity
from ..models.insight_dto_status import InsightDTOStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.insight_dto_evidence import InsightDTOEvidence
    from ..models.trace_filter_dto import TraceFilterDTO


T = TypeVar("T", bound="InsightDTO")


@_attrs_define
class InsightDTO:
    """
    Attributes:
        baseline_value (float):
        current_value (float):
        environment_id (str):
        evidence (InsightDTOEvidence):
        filter_ (TraceFilterDTO):
        first_detected_at (datetime.datetime):
        impact_tokens (int):
        impact_usd (float):
        insight_id (str):
        kind (InsightDTOKind):
        last_detected_at (datetime.datetime):
        opened_at (datetime.datetime):
        reopen_count (int):
        severity (InsightDTOSeverity):
        status (InsightDTOStatus):
        subject (str):
        subject_type (str): tool, model, agent or runs
        summary (str):
        title (str):
        trace_ids (list[str] | None):
        unit (str): ratio, usd, tokens, ms or count
        window_end (datetime.datetime):
        window_start (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
        resolved_at (datetime.datetime | Unset):
    """

    baseline_value: float
    current_value: float
    environment_id: str
    evidence: InsightDTOEvidence
    filter_: TraceFilterDTO
    first_detected_at: datetime.datetime
    impact_tokens: int
    impact_usd: float
    insight_id: str
    kind: InsightDTOKind
    last_detected_at: datetime.datetime
    opened_at: datetime.datetime
    reopen_count: int
    severity: InsightDTOSeverity
    status: InsightDTOStatus
    subject: str
    subject_type: str
    summary: str
    title: str
    trace_ids: list[str] | None
    unit: str
    window_end: datetime.datetime
    window_start: datetime.datetime
    schema: str | Unset = UNSET
    resolved_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.insight_dto_evidence import InsightDTOEvidence
        from ..models.trace_filter_dto import TraceFilterDTO

        baseline_value = self.baseline_value

        current_value = self.current_value

        environment_id = self.environment_id

        evidence = self.evidence.to_dict()

        filter_ = self.filter_.to_dict()

        first_detected_at = self.first_detected_at.isoformat()

        impact_tokens = self.impact_tokens

        impact_usd = self.impact_usd

        insight_id = self.insight_id

        kind = self.kind.value

        last_detected_at = self.last_detected_at.isoformat()

        opened_at = self.opened_at.isoformat()

        reopen_count = self.reopen_count

        severity = self.severity.value

        status = self.status.value

        subject = self.subject

        subject_type = self.subject_type

        summary = self.summary

        title = self.title

        trace_ids: list[str] | None
        if isinstance(self.trace_ids, list):
            trace_ids = self.trace_ids

        else:
            trace_ids = self.trace_ids

        unit = self.unit

        window_end = self.window_end.isoformat()

        window_start = self.window_start.isoformat()

        schema = self.schema

        resolved_at: str | Unset = UNSET
        if not isinstance(self.resolved_at, Unset):
            resolved_at = self.resolved_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "baselineValue": baseline_value,
                "currentValue": current_value,
                "environmentId": environment_id,
                "evidence": evidence,
                "filter": filter_,
                "firstDetectedAt": first_detected_at,
                "impactTokens": impact_tokens,
                "impactUsd": impact_usd,
                "insightId": insight_id,
                "kind": kind,
                "lastDetectedAt": last_detected_at,
                "openedAt": opened_at,
                "reopenCount": reopen_count,
                "severity": severity,
                "status": status,
                "subject": subject,
                "subjectType": subject_type,
                "summary": summary,
                "title": title,
                "traceIds": trace_ids,
                "unit": unit,
                "windowEnd": window_end,
                "windowStart": window_start,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if resolved_at is not UNSET:
            field_dict["resolvedAt"] = resolved_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight_dto_evidence import InsightDTOEvidence
        from ..models.trace_filter_dto import TraceFilterDTO

        d = dict(src_dict)
        baseline_value = d.pop("baselineValue")

        current_value = d.pop("currentValue")

        environment_id = d.pop("environmentId")

        evidence = InsightDTOEvidence.from_dict(d.pop("evidence"))

        filter_ = TraceFilterDTO.from_dict(d.pop("filter"))

        first_detected_at = isoparse(d.pop("firstDetectedAt"))

        impact_tokens = d.pop("impactTokens")

        impact_usd = d.pop("impactUsd")

        insight_id = d.pop("insightId")

        kind = InsightDTOKind(d.pop("kind"))

        last_detected_at = isoparse(d.pop("lastDetectedAt"))

        opened_at = isoparse(d.pop("openedAt"))

        reopen_count = d.pop("reopenCount")

        severity = InsightDTOSeverity(d.pop("severity"))

        status = InsightDTOStatus(d.pop("status"))

        subject = d.pop("subject")

        subject_type = d.pop("subjectType")

        summary = d.pop("summary")

        title = d.pop("title")

        def _parse_trace_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                trace_ids_type_0 = cast(list[str], data)

                return trace_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        trace_ids = _parse_trace_ids(d.pop("traceIds"))

        unit = d.pop("unit")

        window_end = isoparse(d.pop("windowEnd"))

        window_start = isoparse(d.pop("windowStart"))

        schema = d.pop("$schema", UNSET)

        _resolved_at = d.pop("resolvedAt", UNSET)
        resolved_at: datetime.datetime | Unset
        if isinstance(_resolved_at, Unset):
            resolved_at = UNSET
        else:
            resolved_at = isoparse(_resolved_at)

        insight_dto = cls(
            baseline_value=baseline_value,
            current_value=current_value,
            environment_id=environment_id,
            evidence=evidence,
            filter_=filter_,
            first_detected_at=first_detected_at,
            impact_tokens=impact_tokens,
            impact_usd=impact_usd,
            insight_id=insight_id,
            kind=kind,
            last_detected_at=last_detected_at,
            opened_at=opened_at,
            reopen_count=reopen_count,
            severity=severity,
            status=status,
            subject=subject,
            subject_type=subject_type,
            summary=summary,
            title=title,
            trace_ids=trace_ids,
            unit=unit,
            window_end=window_end,
            window_start=window_start,
            schema=schema,
            resolved_at=resolved_at,
        )

        return insight_dto
