from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_output_body_mode import CreateOutputBodyMode
from ..models.create_output_body_no_data_policy import CreateOutputBodyNoDataPolicy
from ..models.create_output_body_state import CreateOutputBodyState
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateOutputBody")


@_attrs_define
class CreateOutputBody:
    """
    Attributes:
        alert_rule_id (str):
        created_at (str):
        destination (str):
        destination_type (str):
        enabled (bool):
        metric (str):
        mode (CreateOutputBodyMode): threshold compares the value; anomaly compares its robust z-score against the
            rule's own last 24 hours
        name (str):
        no_data_policy (CreateOutputBodyNoDataPolicy): What an empty window means: recover (ok), keep the last state, or
            alert
        operator (str):
        org_id (str):
        state (CreateOutputBodyState):
        threshold (float):
        updated_at (str):
        webhook_secret (str): Signs webhook deliveries (X-AxonPush-Timestamp, X-AxonPush-Signature-V2); only returned on
            create and rotate
        schema (str | Unset): A URL to the JSON Schema for this object.
        agent_name (str | Unset):
        app_id (str | Unset):
        environment_id (str | Unset):
        model (str | Unset):
        release (str | Unset):
        score_name (str | Unset):
        service (str | Unset):
        starter (str | Unset): The starter rule this is, when it is one
        state_changed_at (str | Unset):
        tool_name (str | Unset):
        warning_threshold (float | Unset):
    """

    alert_rule_id: str
    created_at: str
    destination: str
    destination_type: str
    enabled: bool
    metric: str
    mode: CreateOutputBodyMode
    name: str
    no_data_policy: CreateOutputBodyNoDataPolicy
    operator: str
    org_id: str
    state: CreateOutputBodyState
    threshold: float
    updated_at: str
    webhook_secret: str
    schema: str | Unset = UNSET
    agent_name: str | Unset = UNSET
    app_id: str | Unset = UNSET
    environment_id: str | Unset = UNSET
    model: str | Unset = UNSET
    release: str | Unset = UNSET
    score_name: str | Unset = UNSET
    service: str | Unset = UNSET
    starter: str | Unset = UNSET
    state_changed_at: str | Unset = UNSET
    tool_name: str | Unset = UNSET
    warning_threshold: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        alert_rule_id = self.alert_rule_id

        created_at = self.created_at

        destination = self.destination

        destination_type = self.destination_type

        enabled = self.enabled

        metric = self.metric

        mode = self.mode.value

        name = self.name

        no_data_policy = self.no_data_policy.value

        operator = self.operator

        org_id = self.org_id

        state = self.state.value

        threshold = self.threshold

        updated_at = self.updated_at

        webhook_secret = self.webhook_secret

        schema = self.schema

        agent_name = self.agent_name

        app_id = self.app_id

        environment_id = self.environment_id

        model = self.model

        release = self.release

        score_name = self.score_name

        service = self.service

        starter = self.starter

        state_changed_at = self.state_changed_at

        tool_name = self.tool_name

        warning_threshold = self.warning_threshold

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "alertRuleId": alert_rule_id,
                "createdAt": created_at,
                "destination": destination,
                "destinationType": destination_type,
                "enabled": enabled,
                "metric": metric,
                "mode": mode,
                "name": name,
                "noDataPolicy": no_data_policy,
                "operator": operator,
                "orgId": org_id,
                "state": state,
                "threshold": threshold,
                "updatedAt": updated_at,
                "webhookSecret": webhook_secret,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if agent_name is not UNSET:
            field_dict["agentName"] = agent_name
        if app_id is not UNSET:
            field_dict["appId"] = app_id
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if model is not UNSET:
            field_dict["model"] = model
        if release is not UNSET:
            field_dict["release"] = release
        if score_name is not UNSET:
            field_dict["scoreName"] = score_name
        if service is not UNSET:
            field_dict["service"] = service
        if starter is not UNSET:
            field_dict["starter"] = starter
        if state_changed_at is not UNSET:
            field_dict["stateChangedAt"] = state_changed_at
        if tool_name is not UNSET:
            field_dict["toolName"] = tool_name
        if warning_threshold is not UNSET:
            field_dict["warningThreshold"] = warning_threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alert_rule_id = d.pop("alertRuleId")

        created_at = d.pop("createdAt")

        destination = d.pop("destination")

        destination_type = d.pop("destinationType")

        enabled = d.pop("enabled")

        metric = d.pop("metric")

        mode = CreateOutputBodyMode(d.pop("mode"))

        name = d.pop("name")

        no_data_policy = CreateOutputBodyNoDataPolicy(d.pop("noDataPolicy"))

        operator = d.pop("operator")

        org_id = d.pop("orgId")

        state = CreateOutputBodyState(d.pop("state"))

        threshold = d.pop("threshold")

        updated_at = d.pop("updatedAt")

        webhook_secret = d.pop("webhookSecret")

        schema = d.pop("$schema", UNSET)

        agent_name = d.pop("agentName", UNSET)

        app_id = d.pop("appId", UNSET)

        environment_id = d.pop("environmentId", UNSET)

        model = d.pop("model", UNSET)

        release = d.pop("release", UNSET)

        score_name = d.pop("scoreName", UNSET)

        service = d.pop("service", UNSET)

        starter = d.pop("starter", UNSET)

        state_changed_at = d.pop("stateChangedAt", UNSET)

        tool_name = d.pop("toolName", UNSET)

        warning_threshold = d.pop("warningThreshold", UNSET)

        create_output_body = cls(
            alert_rule_id=alert_rule_id,
            created_at=created_at,
            destination=destination,
            destination_type=destination_type,
            enabled=enabled,
            metric=metric,
            mode=mode,
            name=name,
            no_data_policy=no_data_policy,
            operator=operator,
            org_id=org_id,
            state=state,
            threshold=threshold,
            updated_at=updated_at,
            webhook_secret=webhook_secret,
            schema=schema,
            agent_name=agent_name,
            app_id=app_id,
            environment_id=environment_id,
            model=model,
            release=release,
            score_name=score_name,
            service=service,
            starter=starter,
            state_changed_at=state_changed_at,
            tool_name=tool_name,
            warning_threshold=warning_threshold,
        )

        return create_output_body
