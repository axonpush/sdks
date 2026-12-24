from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.release_service_dto import ReleaseServiceDTO


T = TypeVar("T", bound="ReleaseDTO")


@_attrs_define
class ReleaseDTO:
    """
    Attributes:
        abnormal_sessions (int):
        agent_runs (int): Traces with agent work carrying this release in the window
        agents (int): Distinct agents seen on this release in the window
        crashed_sessions (int):
        crashed_users (int):
        errored_sessions (int):
        errors (int): Error events carrying this release in the window, in whole hours
        events (int): Events carrying this release in the window, including those a filter dropped
        new_issues (int): Issues first seen in the window on this release
        release (str):
        services (list[ReleaseServiceDTO] | None): Services that ran this release. Two services can use the same
            version, so compare per service.
        sessions (int):
        users (int):
        adoption_pct (float | Unset): Share of all sessions in the window
        crash_free_sessions_pct (float | Unset):
        crash_free_users_pct (float | Unset):
        first_seen (str | Unset): First seen in the last 45 days, also when that is before the window
        last_seen (str | Unset):
    """

    abnormal_sessions: int
    agent_runs: int
    agents: int
    crashed_sessions: int
    crashed_users: int
    errored_sessions: int
    errors: int
    events: int
    new_issues: int
    release: str
    services: list[ReleaseServiceDTO] | None
    sessions: int
    users: int
    adoption_pct: float | Unset = UNSET
    crash_free_sessions_pct: float | Unset = UNSET
    crash_free_users_pct: float | Unset = UNSET
    first_seen: str | Unset = UNSET
    last_seen: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.release_service_dto import ReleaseServiceDTO

        abnormal_sessions = self.abnormal_sessions

        agent_runs = self.agent_runs

        agents = self.agents

        crashed_sessions = self.crashed_sessions

        crashed_users = self.crashed_users

        errored_sessions = self.errored_sessions

        errors = self.errors

        events = self.events

        new_issues = self.new_issues

        release = self.release

        services: list[dict[str, Any]] | None
        if isinstance(self.services, list):
            services = []
            for services_type_0_item_data in self.services:
                services_type_0_item = services_type_0_item_data.to_dict()
                services.append(services_type_0_item)

        else:
            services = self.services

        sessions = self.sessions

        users = self.users

        adoption_pct = self.adoption_pct

        crash_free_sessions_pct = self.crash_free_sessions_pct

        crash_free_users_pct = self.crash_free_users_pct

        first_seen = self.first_seen

        last_seen = self.last_seen

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "abnormalSessions": abnormal_sessions,
                "agentRuns": agent_runs,
                "agents": agents,
                "crashedSessions": crashed_sessions,
                "crashedUsers": crashed_users,
                "erroredSessions": errored_sessions,
                "errors": errors,
                "events": events,
                "newIssues": new_issues,
                "release": release,
                "services": services,
                "sessions": sessions,
                "users": users,
            }
        )
        if adoption_pct is not UNSET:
            field_dict["adoptionPct"] = adoption_pct
        if crash_free_sessions_pct is not UNSET:
            field_dict["crashFreeSessionsPct"] = crash_free_sessions_pct
        if crash_free_users_pct is not UNSET:
            field_dict["crashFreeUsersPct"] = crash_free_users_pct
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.release_service_dto import ReleaseServiceDTO

        d = dict(src_dict)
        abnormal_sessions = d.pop("abnormalSessions")

        agent_runs = d.pop("agentRuns")

        agents = d.pop("agents")

        crashed_sessions = d.pop("crashedSessions")

        crashed_users = d.pop("crashedUsers")

        errored_sessions = d.pop("erroredSessions")

        errors = d.pop("errors")

        events = d.pop("events")

        new_issues = d.pop("newIssues")

        release = d.pop("release")

        def _parse_services(data: object) -> list[ReleaseServiceDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                services_type_0 = []
                _services_type_0 = data
                for services_type_0_item_data in _services_type_0:
                    services_type_0_item = ReleaseServiceDTO.from_dict(
                        services_type_0_item_data
                    )

                    services_type_0.append(services_type_0_item)

                return services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReleaseServiceDTO] | None, data)

        services = _parse_services(d.pop("services"))

        sessions = d.pop("sessions")

        users = d.pop("users")

        adoption_pct = d.pop("adoptionPct", UNSET)

        crash_free_sessions_pct = d.pop("crashFreeSessionsPct", UNSET)

        crash_free_users_pct = d.pop("crashFreeUsersPct", UNSET)

        first_seen = d.pop("firstSeen", UNSET)

        last_seen = d.pop("lastSeen", UNSET)

        release_dto = cls(
            abnormal_sessions=abnormal_sessions,
            agent_runs=agent_runs,
            agents=agents,
            crashed_sessions=crashed_sessions,
            crashed_users=crashed_users,
            errored_sessions=errored_sessions,
            errors=errors,
            events=events,
            new_issues=new_issues,
            release=release,
            services=services,
            sessions=sessions,
            users=users,
            adoption_pct=adoption_pct,
            crash_free_sessions_pct=crash_free_sessions_pct,
            crash_free_users_pct=crash_free_users_pct,
            first_seen=first_seen,
            last_seen=last_seen,
        )

        return release_dto
