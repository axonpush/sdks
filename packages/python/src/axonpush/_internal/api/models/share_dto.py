from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ShareDTO")


@_attrs_define
class ShareDTO:
    """
    Attributes:
        active (bool):
        created_at (datetime.datetime):
        report_id (str):
        share_id (str):
        expires_at (datetime.datetime | Unset):
        revoked_at (datetime.datetime | Unset):
    """

    active: bool
    created_at: datetime.datetime
    report_id: str
    share_id: str
    expires_at: datetime.datetime | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_at = self.created_at.isoformat()

        report_id = self.report_id

        share_id = self.share_id

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "active": active,
                "createdAt": created_at,
                "reportId": report_id,
                "shareId": share_id,
            }
        )
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if revoked_at is not UNSET:
            field_dict["revokedAt"] = revoked_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        created_at = isoparse(d.pop("createdAt"))

        report_id = d.pop("reportId")

        share_id = d.pop("shareId")

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        _revoked_at = d.pop("revokedAt", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = isoparse(_revoked_at)

        share_dto = cls(
            active=active,
            created_at=created_at,
            report_id=report_id,
            share_id=share_id,
            expires_at=expires_at,
            revoked_at=revoked_at,
        )

        return share_dto
