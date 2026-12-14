from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SendDTO")


@_attrs_define
class SendDTO:
    """
    Attributes:
        at (datetime.datetime):
        delivered (int):
        failed (int):
        recipients (int):
    """

    at: datetime.datetime
    delivered: int
    failed: int
    recipients: int

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        delivered = self.delivered

        failed = self.failed

        recipients = self.recipients

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "delivered": delivered,
                "failed": failed,
                "recipients": recipients,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = isoparse(d.pop("at"))

        delivered = d.pop("delivered")

        failed = d.pop("failed")

        recipients = d.pop("recipients")

        send_dto = cls(
            at=at,
            delivered=delivered,
            failed=failed,
            recipients=recipients,
        )

        return send_dto
