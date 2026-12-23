from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_ingest_rule_input_body_action import (
    UpdateIngestRuleInputBodyAction,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rule_match import RuleMatch


T = TypeVar("T", bound="UpdateIngestRuleInputBody")


@_attrs_define
class UpdateIngestRuleInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        action (UpdateIngestRuleInputBodyAction | Unset):
        enabled (bool | Unset):
        keep_percent (int | Unset):
        match (RuleMatch | Unset):
        name (str | Unset):
    """

    schema: str | Unset = UNSET
    action: UpdateIngestRuleInputBodyAction | Unset = UNSET
    enabled: bool | Unset = UNSET
    keep_percent: int | Unset = UNSET
    match: RuleMatch | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.rule_match import RuleMatch

        schema = self.schema

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value

        enabled = self.enabled

        keep_percent = self.keep_percent

        match: dict[str, Any] | Unset = UNSET
        if not isinstance(self.match, Unset):
            match = self.match.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if action is not UNSET:
            field_dict["action"] = action
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if keep_percent is not UNSET:
            field_dict["keepPercent"] = keep_percent
        if match is not UNSET:
            field_dict["match"] = match
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_match import RuleMatch

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        _action = d.pop("action", UNSET)
        action: UpdateIngestRuleInputBodyAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = UpdateIngestRuleInputBodyAction(_action)

        enabled = d.pop("enabled", UNSET)

        keep_percent = d.pop("keepPercent", UNSET)

        _match = d.pop("match", UNSET)
        match: RuleMatch | Unset
        if isinstance(_match, Unset):
            match = UNSET
        else:
            match = RuleMatch.from_dict(_match)

        name = d.pop("name", UNSET)

        update_ingest_rule_input_body = cls(
            schema=schema,
            action=action,
            enabled=enabled,
            keep_percent=keep_percent,
            match=match,
            name=name,
        )

        return update_ingest_rule_input_body
