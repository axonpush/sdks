from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.release_service_dto import ReleaseServiceDTO


T = TypeVar("T", bound="ReleaseView")


@_attrs_define
class ReleaseView:
    """
    Attributes:
        first_seen (str):
        new_issues (int): Issues first seen on this release, in the last 7 days, or 30 for an older release
        release (str):
        services (list[ReleaseServiceDTO] | None): Runs, failures and p95 on this release and on the previous one, per
            service
    """

    first_seen: str
    new_issues: int
    release: str
    services: list[ReleaseServiceDTO] | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.release_service_dto import ReleaseServiceDTO

        first_seen = self.first_seen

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

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "firstSeen": first_seen,
                "newIssues": new_issues,
                "release": release,
                "services": services,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.release_service_dto import ReleaseServiceDTO

        d = dict(src_dict)
        first_seen = d.pop("firstSeen")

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

        release_view = cls(
            first_seen=first_seen,
            new_issues=new_issues,
            release=release,
            services=services,
        )

        return release_view
