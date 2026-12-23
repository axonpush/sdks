from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_ingest_rule_input_body_action import (
    CreateIngestRuleInputBodyAction,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rule_match import RuleMatch


T = TypeVar("T", bound="CreateIngestRuleInputBody")


@_attrs_define
class CreateIngestRuleInputBody:
    """
    Attributes:
        action (CreateIngestRuleInputBodyAction):
        match (RuleMatch):
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        enabled (bool | Unset): Defaults to true
        keep_percent (int | Unset): Required for sample: 1 to 99
    """

    action: CreateIngestRuleInputBodyAction
    match: RuleMatch
    name: str
    schema: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    keep_percent: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.rule_match import RuleMatch

        action = self.action.value

        match = self.match.to_dict()

        name = self.name

        schema = self.schema

        enabled = self.enabled

        keep_percent = self.keep_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "match": match,
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if keep_percent is not UNSET:
            field_dict["keepPercent"] = keep_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_match import RuleMatch

        d = dict(src_dict)
        action = CreateIngestRuleInputBodyAction(d.pop("action"))

        match = RuleMatch.from_dict(d.pop("match"))

        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        enabled = d.pop("enabled", UNSET)

        keep_percent = d.pop("keepPercent", UNSET)

        create_ingest_rule_input_body = cls(
            action=action,
            match=match,
            name=name,
            schema=schema,
            enabled=enabled,
            keep_percent=keep_percent,
        )

        return create_ingest_rule_input_body
