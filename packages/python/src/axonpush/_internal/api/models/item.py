from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.item_kind import ItemKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="Item")


@_attrs_define
class Item:
    """
    Attributes:
        at (str):
        id (str): Event id for telemetry (read it with telemetry_content); an opaque key otherwise
        kind (ItemKind): What kind of record this is
        matched_on (list[str] | None): Which ids of the record equal the one asked for: trace, span, session,
            conversation, user, record, case. record covers request ids, job run ids and the organization's record id
            attributes
        agent_name (str | Unset):
        app_id (str | Unset):
        case_key (str | Unset):
        duration_ms (float | Unset):
        environment_id (str | Unset):
        error_fingerprint (str | Unset): Issue this failure belongs to
        error_type (str | Unset):
        label (str | Unset): Plain-language title of an activity record
        message (str | Unset): Log or error text, shortened; only for callers who can read content
        name (str | Unset): Operation, activity or workflow name
        service (str | Unset):
        span_id (str | Unset):
        status (str | Unset): Span status, activity outcome or case verdict
        tool_name (str | Unset):
        trace_id (str | Unset):
        workflow_id (str | Unset):
        workspace_id (str | Unset):
    """

    at: str
    id: str
    kind: ItemKind
    matched_on: list[str] | None
    agent_name: str | Unset = UNSET
    app_id: str | Unset = UNSET
    case_key: str | Unset = UNSET
    duration_ms: float | Unset = UNSET
    environment_id: str | Unset = UNSET
    error_fingerprint: str | Unset = UNSET
    error_type: str | Unset = UNSET
    label: str | Unset = UNSET
    message: str | Unset = UNSET
    name: str | Unset = UNSET
    service: str | Unset = UNSET
    span_id: str | Unset = UNSET
    status: str | Unset = UNSET
    tool_name: str | Unset = UNSET
    trace_id: str | Unset = UNSET
    workflow_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        id = self.id

        kind = self.kind.value

        matched_on: list[str] | None
        if isinstance(self.matched_on, list):
            matched_on = self.matched_on

        else:
            matched_on = self.matched_on

        agent_name = self.agent_name

        app_id = self.app_id

        case_key = self.case_key

        duration_ms = self.duration_ms

        environment_id = self.environment_id

        error_fingerprint = self.error_fingerprint

        error_type = self.error_type

        label = self.label

        message = self.message

        name = self.name

        service = self.service

        span_id = self.span_id

        status = self.status

        tool_name = self.tool_name

        trace_id = self.trace_id

        workflow_id = self.workflow_id

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "id": id,
                "kind": kind,
                "matchedOn": matched_on,
            }
        )
        if agent_name is not UNSET:
            field_dict["agentName"] = agent_name
        if app_id is not UNSET:
            field_dict["appId"] = app_id
        if case_key is not UNSET:
            field_dict["caseKey"] = case_key
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if error_fingerprint is not UNSET:
            field_dict["errorFingerprint"] = error_fingerprint
        if error_type is not UNSET:
            field_dict["errorType"] = error_type
        if label is not UNSET:
            field_dict["label"] = label
        if message is not UNSET:
            field_dict["message"] = message
        if name is not UNSET:
            field_dict["name"] = name
        if service is not UNSET:
            field_dict["service"] = service
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if status is not UNSET:
            field_dict["status"] = status
        if tool_name is not UNSET:
            field_dict["toolName"] = tool_name
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id
        if workflow_id is not UNSET:
            field_dict["workflowId"] = workflow_id
        if workspace_id is not UNSET:
            field_dict["workspaceId"] = workspace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = d.pop("at")

        id = d.pop("id")

        kind = ItemKind(d.pop("kind"))

        def _parse_matched_on(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                matched_on_type_0 = cast(list[str], data)

                return matched_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        matched_on = _parse_matched_on(d.pop("matchedOn"))

        agent_name = d.pop("agentName", UNSET)

        app_id = d.pop("appId", UNSET)

        case_key = d.pop("caseKey", UNSET)

        duration_ms = d.pop("durationMs", UNSET)

        environment_id = d.pop("environmentId", UNSET)

        error_fingerprint = d.pop("errorFingerprint", UNSET)

        error_type = d.pop("errorType", UNSET)

        label = d.pop("label", UNSET)

        message = d.pop("message", UNSET)

        name = d.pop("name", UNSET)

        service = d.pop("service", UNSET)

        span_id = d.pop("spanId", UNSET)

        status = d.pop("status", UNSET)

        tool_name = d.pop("toolName", UNSET)

        trace_id = d.pop("traceId", UNSET)

        workflow_id = d.pop("workflowId", UNSET)

        workspace_id = d.pop("workspaceId", UNSET)

        item = cls(
            at=at,
            id=id,
            kind=kind,
            matched_on=matched_on,
            agent_name=agent_name,
            app_id=app_id,
            case_key=case_key,
            duration_ms=duration_ms,
            environment_id=environment_id,
            error_fingerprint=error_fingerprint,
            error_type=error_type,
            label=label,
            message=message,
            name=name,
            service=service,
            span_id=span_id,
            status=status,
            tool_name=tool_name,
            trace_id=trace_id,
            workflow_id=workflow_id,
            workspace_id=workspace_id,
        )

        return item
