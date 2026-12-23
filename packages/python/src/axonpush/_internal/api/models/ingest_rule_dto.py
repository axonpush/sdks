from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ingest_rule_dto_action import IngestRuleDTOAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rule_match import RuleMatch


T = TypeVar("T", bound="IngestRuleDTO")


@_attrs_define
class IngestRuleDTO:
    """
    Attributes:
        action (IngestRuleDTOAction):
        app_id (str):
        created_at (str):
        created_by (str):
        dropped_today (int): Events dropped since midnight UTC
        dropped_total (int):
        dropped_week (int): Events dropped in the last 7 days
        enabled (bool):
        id (str):
        keep_percent (int): Share of matching events a sample rule keeps; 0 for a drop rule
        match (RuleMatch):
        name (str):
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        last_dropped_at (str | Unset):
    """

    action: IngestRuleDTOAction
    app_id: str
    created_at: str
    created_by: str
    dropped_today: int
    dropped_total: int
    dropped_week: int
    enabled: bool
    id: str
    keep_percent: int
    match: RuleMatch
    name: str
    updated_at: str
    schema: str | Unset = UNSET
    last_dropped_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.rule_match import RuleMatch

        action = self.action.value

        app_id = self.app_id

        created_at = self.created_at

        created_by = self.created_by

        dropped_today = self.dropped_today

        dropped_total = self.dropped_total

        dropped_week = self.dropped_week

        enabled = self.enabled

        id = self.id

        keep_percent = self.keep_percent

        match = self.match.to_dict()

        name = self.name

        updated_at = self.updated_at

        schema = self.schema

        last_dropped_at = self.last_dropped_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "appId": app_id,
                "createdAt": created_at,
                "createdBy": created_by,
                "droppedToday": dropped_today,
                "droppedTotal": dropped_total,
                "droppedWeek": dropped_week,
                "enabled": enabled,
                "id": id,
                "keepPercent": keep_percent,
                "match": match,
                "name": name,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if last_dropped_at is not UNSET:
            field_dict["lastDroppedAt"] = last_dropped_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_match import RuleMatch

        d = dict(src_dict)
        action = IngestRuleDTOAction(d.pop("action"))

        app_id = d.pop("appId")

        created_at = d.pop("createdAt")

        created_by = d.pop("createdBy")

        dropped_today = d.pop("droppedToday")

        dropped_total = d.pop("droppedTotal")

        dropped_week = d.pop("droppedWeek")

        enabled = d.pop("enabled")

        id = d.pop("id")

        keep_percent = d.pop("keepPercent")

        match = RuleMatch.from_dict(d.pop("match"))

        name = d.pop("name")

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        last_dropped_at = d.pop("lastDroppedAt", UNSET)

        ingest_rule_dto = cls(
            action=action,
            app_id=app_id,
            created_at=created_at,
            created_by=created_by,
            dropped_today=dropped_today,
            dropped_total=dropped_total,
            dropped_week=dropped_week,
            enabled=enabled,
            id=id,
            keep_percent=keep_percent,
            match=match,
            name=name,
            updated_at=updated_at,
            schema=schema,
            last_dropped_at=last_dropped_at,
        )

        return ingest_rule_dto
