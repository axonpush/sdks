from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_input_body_1_destination_type import (
    UpdateInputBody1DestinationType,
)
from ..models.update_input_body_1_metric import UpdateInputBody1Metric
from ..models.update_input_body_1_mode import UpdateInputBody1Mode
from ..models.update_input_body_1_no_data_policy import UpdateInputBody1NoDataPolicy
from ..models.update_input_body_1_operator import UpdateInputBody1Operator
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateInputBody1")


@_attrs_define
class UpdateInputBody1:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        agent_name (str | Unset): Scope to one agent
        clear_warning (bool | Unset): Remove the warning threshold (update only)
        destination (str | Unset):
        destination_type (UpdateInputBody1DestinationType | Unset):
        enabled (bool | Unset):
        metric (UpdateInputBody1Metric | Unset):
        mode (UpdateInputBody1Mode | Unset):
        name (str | Unset):
        no_data_policy (UpdateInputBody1NoDataPolicy | Unset):
        operator (UpdateInputBody1Operator | Unset):
        score_name (str | Unset): The score the score metric averages
        threshold (float | Unset):
        tool_name (str | Unset): Scope to one tool
        warning_threshold (float | Unset): Fires a warning first; must be reached before threshold
    """

    schema: str | Unset = UNSET
    agent_name: str | Unset = UNSET
    clear_warning: bool | Unset = UNSET
    destination: str | Unset = UNSET
    destination_type: UpdateInputBody1DestinationType | Unset = UNSET
    enabled: bool | Unset = UNSET
    metric: UpdateInputBody1Metric | Unset = UNSET
    mode: UpdateInputBody1Mode | Unset = UNSET
    name: str | Unset = UNSET
    no_data_policy: UpdateInputBody1NoDataPolicy | Unset = UNSET
    operator: UpdateInputBody1Operator | Unset = UNSET
    score_name: str | Unset = UNSET
    threshold: float | Unset = UNSET
    tool_name: str | Unset = UNSET
    warning_threshold: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        agent_name = self.agent_name

        clear_warning = self.clear_warning

        destination = self.destination

        destination_type: str | Unset = UNSET
        if not isinstance(self.destination_type, Unset):
            destination_type = self.destination_type.value

        enabled = self.enabled

        metric: str | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric.value

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        name = self.name

        no_data_policy: str | Unset = UNSET
        if not isinstance(self.no_data_policy, Unset):
            no_data_policy = self.no_data_policy.value

        operator: str | Unset = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator.value

        score_name = self.score_name

        threshold = self.threshold

        tool_name = self.tool_name

        warning_threshold = self.warning_threshold

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if agent_name is not UNSET:
            field_dict["agentName"] = agent_name
        if clear_warning is not UNSET:
            field_dict["clearWarning"] = clear_warning
        if destination is not UNSET:
            field_dict["destination"] = destination
        if destination_type is not UNSET:
            field_dict["destinationType"] = destination_type
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if metric is not UNSET:
            field_dict["metric"] = metric
        if mode is not UNSET:
            field_dict["mode"] = mode
        if name is not UNSET:
            field_dict["name"] = name
        if no_data_policy is not UNSET:
            field_dict["noDataPolicy"] = no_data_policy
        if operator is not UNSET:
            field_dict["operator"] = operator
        if score_name is not UNSET:
            field_dict["scoreName"] = score_name
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if tool_name is not UNSET:
            field_dict["toolName"] = tool_name
        if warning_threshold is not UNSET:
            field_dict["warningThreshold"] = warning_threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        agent_name = d.pop("agentName", UNSET)

        clear_warning = d.pop("clearWarning", UNSET)

        destination = d.pop("destination", UNSET)

        _destination_type = d.pop("destinationType", UNSET)
        destination_type: UpdateInputBody1DestinationType | Unset
        if isinstance(_destination_type, Unset):
            destination_type = UNSET
        else:
            destination_type = UpdateInputBody1DestinationType(_destination_type)

        enabled = d.pop("enabled", UNSET)

        _metric = d.pop("metric", UNSET)
        metric: UpdateInputBody1Metric | Unset
        if isinstance(_metric, Unset):
            metric = UNSET
        else:
            metric = UpdateInputBody1Metric(_metric)

        _mode = d.pop("mode", UNSET)
        mode: UpdateInputBody1Mode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = UpdateInputBody1Mode(_mode)

        name = d.pop("name", UNSET)

        _no_data_policy = d.pop("noDataPolicy", UNSET)
        no_data_policy: UpdateInputBody1NoDataPolicy | Unset
        if isinstance(_no_data_policy, Unset):
            no_data_policy = UNSET
        else:
            no_data_policy = UpdateInputBody1NoDataPolicy(_no_data_policy)

        _operator = d.pop("operator", UNSET)
        operator: UpdateInputBody1Operator | Unset
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = UpdateInputBody1Operator(_operator)

        score_name = d.pop("scoreName", UNSET)

        threshold = d.pop("threshold", UNSET)

        tool_name = d.pop("toolName", UNSET)

        warning_threshold = d.pop("warningThreshold", UNSET)

        update_input_body_1 = cls(
            schema=schema,
            agent_name=agent_name,
            clear_warning=clear_warning,
            destination=destination,
            destination_type=destination_type,
            enabled=enabled,
            metric=metric,
            mode=mode,
            name=name,
            no_data_policy=no_data_policy,
            operator=operator,
            score_name=score_name,
            threshold=threshold,
            tool_name=tool_name,
            warning_threshold=warning_threshold,
        )

        return update_input_body_1
