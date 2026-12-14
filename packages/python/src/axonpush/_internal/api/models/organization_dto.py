from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.organization_dto_account_type import OrganizationDTOAccountType
from ..models.organization_dto_client_count_band import OrganizationDTOClientCountBand
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.features import Features


T = TypeVar("T", bound="OrganizationDTO")


@_attrs_define
class OrganizationDTO:
    """
    Attributes:
        archive_lock (str):
        archive_retention_days (int):
        created_at (str):
        features (Features):
        hot_retention_days (int):
        name (str):
        org_id (str):
        plan (str):
        slug (str):
        subscription_status (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        account_type (OrganizationDTOAccountType | Unset):
        client_count_band (OrganizationDTOClientCountBand | Unset):
        description (str | Unset):
        events_quota_monthly (int | Unset):
        retention_days (int | Unset):
        seat_limit (int | Unset):
        updated_at (str | Unset):
    """

    archive_lock: str
    archive_retention_days: int
    created_at: str
    features: Features
    hot_retention_days: int
    name: str
    org_id: str
    plan: str
    slug: str
    subscription_status: str
    schema: str | Unset = UNSET
    account_type: OrganizationDTOAccountType | Unset = UNSET
    client_count_band: OrganizationDTOClientCountBand | Unset = UNSET
    description: str | Unset = UNSET
    events_quota_monthly: int | Unset = UNSET
    retention_days: int | Unset = UNSET
    seat_limit: int | Unset = UNSET
    updated_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.features import Features

        archive_lock = self.archive_lock

        archive_retention_days = self.archive_retention_days

        created_at = self.created_at

        features = self.features.to_dict()

        hot_retention_days = self.hot_retention_days

        name = self.name

        org_id = self.org_id

        plan = self.plan

        slug = self.slug

        subscription_status = self.subscription_status

        schema = self.schema

        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type.value

        client_count_band: str | Unset = UNSET
        if not isinstance(self.client_count_band, Unset):
            client_count_band = self.client_count_band.value

        description = self.description

        events_quota_monthly = self.events_quota_monthly

        retention_days = self.retention_days

        seat_limit = self.seat_limit

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "archiveLock": archive_lock,
                "archiveRetentionDays": archive_retention_days,
                "createdAt": created_at,
                "features": features,
                "hotRetentionDays": hot_retention_days,
                "name": name,
                "orgId": org_id,
                "plan": plan,
                "slug": slug,
                "subscriptionStatus": subscription_status,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if client_count_band is not UNSET:
            field_dict["clientCountBand"] = client_count_band
        if description is not UNSET:
            field_dict["description"] = description
        if events_quota_monthly is not UNSET:
            field_dict["eventsQuotaMonthly"] = events_quota_monthly
        if retention_days is not UNSET:
            field_dict["retentionDays"] = retention_days
        if seat_limit is not UNSET:
            field_dict["seatLimit"] = seat_limit
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.features import Features

        d = dict(src_dict)
        archive_lock = d.pop("archiveLock")

        archive_retention_days = d.pop("archiveRetentionDays")

        created_at = d.pop("createdAt")

        features = Features.from_dict(d.pop("features"))

        hot_retention_days = d.pop("hotRetentionDays")

        name = d.pop("name")

        org_id = d.pop("orgId")

        plan = d.pop("plan")

        slug = d.pop("slug")

        subscription_status = d.pop("subscriptionStatus")

        schema = d.pop("$schema", UNSET)

        _account_type = d.pop("accountType", UNSET)
        account_type: OrganizationDTOAccountType | Unset
        if isinstance(_account_type, Unset):
            account_type = UNSET
        else:
            account_type = OrganizationDTOAccountType(_account_type)

        _client_count_band = d.pop("clientCountBand", UNSET)
        client_count_band: OrganizationDTOClientCountBand | Unset
        if isinstance(_client_count_band, Unset):
            client_count_band = UNSET
        else:
            client_count_band = OrganizationDTOClientCountBand(_client_count_band)

        description = d.pop("description", UNSET)

        events_quota_monthly = d.pop("eventsQuotaMonthly", UNSET)

        retention_days = d.pop("retentionDays", UNSET)

        seat_limit = d.pop("seatLimit", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        organization_dto = cls(
            archive_lock=archive_lock,
            archive_retention_days=archive_retention_days,
            created_at=created_at,
            features=features,
            hot_retention_days=hot_retention_days,
            name=name,
            org_id=org_id,
            plan=plan,
            slug=slug,
            subscription_status=subscription_status,
            schema=schema,
            account_type=account_type,
            client_count_band=client_count_band,
            description=description,
            events_quota_monthly=events_quota_monthly,
            retention_days=retention_days,
            seat_limit=seat_limit,
            updated_at=updated_at,
        )

        return organization_dto
