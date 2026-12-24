from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.attention_kind import AttentionKind
from ..models.attention_severity import AttentionSeverity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.open_ import Open


T = TypeVar("T", bound="Attention")


@_attrs_define
class Attention:
    """
    Attributes:
        count (int): Commitments missed, runs failed in a row, services silent, times the issue happened or items lost
        kind (AttentionKind):
        open_ (Open):
        severity (AttentionSeverity):
        title (str):
        app_id (str | Unset):
        environment_id (str | Unset):
        reason (str | Unset):
        service (str | Unset):
        since (str | Unset): Since when; for lost telemetry, the start of the first day counted
    """

    count: int
    kind: AttentionKind
    open_: Open
    severity: AttentionSeverity
    title: str
    app_id: str | Unset = UNSET
    environment_id: str | Unset = UNSET
    reason: str | Unset = UNSET
    service: str | Unset = UNSET
    since: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.open_ import Open

        count = self.count

        kind = self.kind.value

        open_ = self.open_.to_dict()

        severity = self.severity.value

        title = self.title

        app_id = self.app_id

        environment_id = self.environment_id

        reason = self.reason

        service = self.service

        since = self.since

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "kind": kind,
                "open": open_,
                "severity": severity,
                "title": title,
            }
        )
        if app_id is not UNSET:
            field_dict["appId"] = app_id
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if reason is not UNSET:
            field_dict["reason"] = reason
        if service is not UNSET:
            field_dict["service"] = service
        if since is not UNSET:
            field_dict["since"] = since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_ import Open

        d = dict(src_dict)
        count = d.pop("count")

        kind = AttentionKind(d.pop("kind"))

        open_ = Open.from_dict(d.pop("open"))

        severity = AttentionSeverity(d.pop("severity"))

        title = d.pop("title")

        app_id = d.pop("appId", UNSET)

        environment_id = d.pop("environmentId", UNSET)

        reason = d.pop("reason", UNSET)

        service = d.pop("service", UNSET)

        since = d.pop("since", UNSET)

        attention = cls(
            count=count,
            kind=kind,
            open_=open_,
            severity=severity,
            title=title,
            app_id=app_id,
            environment_id=environment_id,
            reason=reason,
            service=service,
            since=since,
        )

        return attention
