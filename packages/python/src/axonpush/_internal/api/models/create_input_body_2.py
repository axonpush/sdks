from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_input_body_2_destination_type import (
    CreateInputBody2DestinationType,
)
from ..models.create_input_body_2_metric import CreateInputBody2Metric
from ..models.create_input_body_2_mode import CreateInputBody2Mode
from ..models.create_input_body_2_no_data_policy import CreateInputBody2NoDataPolicy
from ..models.create_input_body_2_operator import CreateInputBody2Operator
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateInputBody2")


@_attrs_define
class CreateInputBody2:
    """
    Attributes:
        destination (str): Email address or webhook URL; owner with destinationType email writes to the organisation's
            current owner
        destination_type (CreateInputBody2DestinationType):
        metric (CreateInputBody2Metric):
        name (str): Alert rule display name
        operator (CreateInputBody2Operator):
        threshold (float): The critical threshold; last_seen_age is in minutes; job_failures_in_a_row in runs;
            event_count in events per hour; rates (error_rate, tool_failure_rate, refusal_rate, crash_free_rate) are
            percentages from 0 to 100; in anomaly mode, the number of robust standard deviations
        schema (str | Unset): A URL to the JSON Schema for this object.
        agent_name (str | Unset): Scope to one agent
        app_id (str | Unset):
        clear_warning (bool | Unset): Remove the warning threshold (update only)
        enabled (bool | Unset):
        environment_id (str | Unset):
        mode (CreateInputBody2Mode | Unset):
        model (str | Unset):
        no_data_policy (CreateInputBody2NoDataPolicy | Unset):
        release (str | Unset): Release scope; for crash_free_rate, the release whose sessions are measured (empty = all
            releases)
        score_name (str | Unset): The score the score metric averages
        service (str | Unset): Service name; the workflow stage for lifecycle_open; the workflow id for outcome_failed
        tool_name (str | Unset): Scope to one tool
        warning_threshold (float | Unset): Fires a warning first; must be reached before threshold
    """

    destination: str
    destination_type: CreateInputBody2DestinationType
    metric: CreateInputBody2Metric
    name: str
    operator: CreateInputBody2Operator
    threshold: float
    schema: str | Unset = UNSET
    agent_name: str | Unset = UNSET
    app_id: str | Unset = UNSET
    clear_warning: bool | Unset = UNSET
    enabled: bool | Unset = UNSET
    environment_id: str | Unset = UNSET
    mode: CreateInputBody2Mode | Unset = UNSET
    model: str | Unset = UNSET
    no_data_policy: CreateInputBody2NoDataPolicy | Unset = UNSET
    release: str | Unset = UNSET
    score_name: str | Unset = UNSET
    service: str | Unset = UNSET
    tool_name: str | Unset = UNSET
    warning_threshold: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        destination = self.destination

        destination_type = self.destination_type.value

        metric = self.metric.value

        name = self.name

        operator = self.operator.value

        threshold = self.threshold

        schema = self.schema

        agent_name = self.agent_name

        app_id = self.app_id

        clear_warning = self.clear_warning

        enabled = self.enabled

        environment_id = self.environment_id

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        model = self.model

        no_data_policy: str | Unset = UNSET
        if not isinstance(self.no_data_policy, Unset):
            no_data_policy = self.no_data_policy.value

        release = self.release

        score_name = self.score_name

        service = self.service

        tool_name = self.tool_name

        warning_threshold = self.warning_threshold

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "destination": destination,
                "destinationType": destination_type,
                "metric": metric,
                "name": name,
                "operator": operator,
                "threshold": threshold,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if agent_name is not UNSET:
            field_dict["agentName"] = agent_name
        if app_id is not UNSET:
            field_dict["appId"] = app_id
        if clear_warning is not UNSET:
            field_dict["clearWarning"] = clear_warning
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if mode is not UNSET:
            field_dict["mode"] = mode
        if model is not UNSET:
            field_dict["model"] = model
        if no_data_policy is not UNSET:
            field_dict["noDataPolicy"] = no_data_policy
        if release is not UNSET:
            field_dict["release"] = release
        if score_name is not UNSET:
            field_dict["scoreName"] = score_name
        if service is not UNSET:
            field_dict["service"] = service
        if tool_name is not UNSET:
            field_dict["toolName"] = tool_name
        if warning_threshold is not UNSET:
            field_dict["warningThreshold"] = warning_threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        destination = d.pop("destination")

        destination_type = CreateInputBody2DestinationType(d.pop("destinationType"))

        metric = CreateInputBody2Metric(d.pop("metric"))

        name = d.pop("name")

        operator = CreateInputBody2Operator(d.pop("operator"))

        threshold = d.pop("threshold")

        schema = d.pop("$schema", UNSET)

        agent_name = d.pop("agentName", UNSET)

        app_id = d.pop("appId", UNSET)

        clear_warning = d.pop("clearWarning", UNSET)

        enabled = d.pop("enabled", UNSET)

        environment_id = d.pop("environmentId", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: CreateInputBody2Mode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = CreateInputBody2Mode(_mode)

        model = d.pop("model", UNSET)

        _no_data_policy = d.pop("noDataPolicy", UNSET)
        no_data_policy: CreateInputBody2NoDataPolicy | Unset
        if isinstance(_no_data_policy, Unset):
            no_data_policy = UNSET
        else:
            no_data_policy = CreateInputBody2NoDataPolicy(_no_data_policy)

        release = d.pop("release", UNSET)

        score_name = d.pop("scoreName", UNSET)

        service = d.pop("service", UNSET)

        tool_name = d.pop("toolName", UNSET)

        warning_threshold = d.pop("warningThreshold", UNSET)

        create_input_body_2 = cls(
            destination=destination,
            destination_type=destination_type,
            metric=metric,
            name=name,
            operator=operator,
            threshold=threshold,
            schema=schema,
            agent_name=agent_name,
            app_id=app_id,
            clear_warning=clear_warning,
            enabled=enabled,
            environment_id=environment_id,
            mode=mode,
            model=model,
            no_data_policy=no_data_policy,
            release=release,
            score_name=score_name,
            service=service,
            tool_name=tool_name,
            warning_threshold=warning_threshold,
        )

        return create_input_body_2
