from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.release_runs_dto import ReleaseRunsDTO


T = TypeVar("T", bound="ReleaseServiceDTO")


@_attrs_define
class ReleaseServiceDTO:
    """
    Attributes:
        app_id (str):
        declared (bool): False when the sender did not name its service
        environment_id (str):
        errors (int):
        events (int):
        first_seen (str):
        last_seen (str):
        service (str):
        previous_release (str | Unset): The release this service ran before this one
        previous_runs (ReleaseRunsDTO | Unset):
        runs (ReleaseRunsDTO | Unset):
    """

    app_id: str
    declared: bool
    environment_id: str
    errors: int
    events: int
    first_seen: str
    last_seen: str
    service: str
    previous_release: str | Unset = UNSET
    previous_runs: ReleaseRunsDTO | Unset = UNSET
    runs: ReleaseRunsDTO | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.release_runs_dto import ReleaseRunsDTO

        app_id = self.app_id

        declared = self.declared

        environment_id = self.environment_id

        errors = self.errors

        events = self.events

        first_seen = self.first_seen

        last_seen = self.last_seen

        service = self.service

        previous_release = self.previous_release

        previous_runs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous_runs, Unset):
            previous_runs = self.previous_runs.to_dict()

        runs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.runs, Unset):
            runs = self.runs.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "declared": declared,
                "environmentId": environment_id,
                "errors": errors,
                "events": events,
                "firstSeen": first_seen,
                "lastSeen": last_seen,
                "service": service,
            }
        )
        if previous_release is not UNSET:
            field_dict["previousRelease"] = previous_release
        if previous_runs is not UNSET:
            field_dict["previousRuns"] = previous_runs
        if runs is not UNSET:
            field_dict["runs"] = runs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.release_runs_dto import ReleaseRunsDTO

        d = dict(src_dict)
        app_id = d.pop("appId")

        declared = d.pop("declared")

        environment_id = d.pop("environmentId")

        errors = d.pop("errors")

        events = d.pop("events")

        first_seen = d.pop("firstSeen")

        last_seen = d.pop("lastSeen")

        service = d.pop("service")

        previous_release = d.pop("previousRelease", UNSET)

        _previous_runs = d.pop("previousRuns", UNSET)
        previous_runs: ReleaseRunsDTO | Unset
        if isinstance(_previous_runs, Unset):
            previous_runs = UNSET
        else:
            previous_runs = ReleaseRunsDTO.from_dict(_previous_runs)

        _runs = d.pop("runs", UNSET)
        runs: ReleaseRunsDTO | Unset
        if isinstance(_runs, Unset):
            runs = UNSET
        else:
            runs = ReleaseRunsDTO.from_dict(_runs)

        release_service_dto = cls(
            app_id=app_id,
            declared=declared,
            environment_id=environment_id,
            errors=errors,
            events=events,
            first_seen=first_seen,
            last_seen=last_seen,
            service=service,
            previous_release=previous_release,
            previous_runs=previous_runs,
            runs=runs,
        )

        return release_service_dto
