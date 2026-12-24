from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceDTO")


@_attrs_define
class ServiceDTO:
    """
    Attributes:
        app_id (str):
        declared (bool): False when the sender did not name its service. Show it as service not declared.
        environment_id (str):
        errors (int):
        events (int): Events in the window, including those a filter dropped
        first_seen (str): In the last 45 days
        hours_reported (int): Hours with events among the last 168 complete hours, or among the last 168 before the
            service stopped
        last_received_at (str):
        last_seen (str):
        service (str): Empty when the sender did not name its service
        silent (bool): Steady, but nothing arrived for 30 minutes, or for twice its usual pause when that is longer
        sources (list[str] | None):
        steady (bool): Declared, and reported in at least 90% of those hours. A service that went silent stays steady
        usual_gap_seconds (float): Nine in ten pauses between one of those hours and the next were no longer than this
        release (str | Unset): Latest release seen
        release_first_seen (str | Unset): When this service first ran that release, in the last 45 days
    """

    app_id: str
    declared: bool
    environment_id: str
    errors: int
    events: int
    first_seen: str
    hours_reported: int
    last_received_at: str
    last_seen: str
    service: str
    silent: bool
    sources: list[str] | None
    steady: bool
    usual_gap_seconds: float
    release: str | Unset = UNSET
    release_first_seen: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        declared = self.declared

        environment_id = self.environment_id

        errors = self.errors

        events = self.events

        first_seen = self.first_seen

        hours_reported = self.hours_reported

        last_received_at = self.last_received_at

        last_seen = self.last_seen

        service = self.service

        silent = self.silent

        sources: list[str] | None
        if isinstance(self.sources, list):
            sources = self.sources

        else:
            sources = self.sources

        steady = self.steady

        usual_gap_seconds = self.usual_gap_seconds

        release = self.release

        release_first_seen = self.release_first_seen

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "declared": declared,
                "environmentId": environment_id,
                "errors": errors,
                "events": events,
                "firstSeen": first_seen,
                "hoursReported": hours_reported,
                "lastReceivedAt": last_received_at,
                "lastSeen": last_seen,
                "service": service,
                "silent": silent,
                "sources": sources,
                "steady": steady,
                "usualGapSeconds": usual_gap_seconds,
            }
        )
        if release is not UNSET:
            field_dict["release"] = release
        if release_first_seen is not UNSET:
            field_dict["releaseFirstSeen"] = release_first_seen

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("appId")

        declared = d.pop("declared")

        environment_id = d.pop("environmentId")

        errors = d.pop("errors")

        events = d.pop("events")

        first_seen = d.pop("firstSeen")

        hours_reported = d.pop("hoursReported")

        last_received_at = d.pop("lastReceivedAt")

        last_seen = d.pop("lastSeen")

        service = d.pop("service")

        silent = d.pop("silent")

        def _parse_sources(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sources_type_0 = cast(list[str], data)

                return sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        sources = _parse_sources(d.pop("sources"))

        steady = d.pop("steady")

        usual_gap_seconds = d.pop("usualGapSeconds")

        release = d.pop("release", UNSET)

        release_first_seen = d.pop("releaseFirstSeen", UNSET)

        service_dto = cls(
            app_id=app_id,
            declared=declared,
            environment_id=environment_id,
            errors=errors,
            events=events,
            first_seen=first_seen,
            hours_reported=hours_reported,
            last_received_at=last_received_at,
            last_seen=last_seen,
            service=service,
            silent=silent,
            sources=sources,
            steady=steady,
            usual_gap_seconds=usual_gap_seconds,
            release=release,
            release_first_seen=release_first_seen,
        )

        return service_dto
