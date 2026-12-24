from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="Missed")


@_attrs_define
class Missed:
    """
    Attributes:
        case_key (str): Case of the newest one
        environment_id (str):
        handled (int): Of those, how many a person marked resolved or dismissed
        latest (datetime.datetime): When the newest one was missed
        missed (int): Commitments still missed, counted as the case list counts them
        reason (str): Reason of the newest one
        requirement (str):
        since (datetime.datetime): When the oldest one was missed, among those nobody handled if there are any
        workflow (str):
    """

    case_key: str
    environment_id: str
    handled: int
    latest: datetime.datetime
    missed: int
    reason: str
    requirement: str
    since: datetime.datetime
    workflow: str

    def to_dict(self) -> dict[str, Any]:
        case_key = self.case_key

        environment_id = self.environment_id

        handled = self.handled

        latest = self.latest.isoformat()

        missed = self.missed

        reason = self.reason

        requirement = self.requirement

        since = self.since.isoformat()

        workflow = self.workflow

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "case_key": case_key,
                "environment_id": environment_id,
                "handled": handled,
                "latest": latest,
                "missed": missed,
                "reason": reason,
                "requirement": requirement,
                "since": since,
                "workflow": workflow,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        case_key = d.pop("case_key")

        environment_id = d.pop("environment_id")

        handled = d.pop("handled")

        latest = isoparse(d.pop("latest"))

        missed = d.pop("missed")

        reason = d.pop("reason")

        requirement = d.pop("requirement")

        since = isoparse(d.pop("since"))

        workflow = d.pop("workflow")

        missed = cls(
            case_key=case_key,
            environment_id=environment_id,
            handled=handled,
            latest=latest,
            missed=missed,
            reason=reason,
            requirement=requirement,
            since=since,
            workflow=workflow,
        )

        return missed
