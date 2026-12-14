from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MemberDTO")


@_attrs_define
class MemberDTO:
    """
    Attributes:
        joined_at (str):
        member_id (str):
        org_id (str):
        role (str):
        user_id (str):
        app_ids (list[str] | None | Unset): Applications a client member can see
        email (str | Unset):
    """

    joined_at: str
    member_id: str
    org_id: str
    role: str
    user_id: str
    app_ids: list[str] | None | Unset = UNSET
    email: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        joined_at = self.joined_at

        member_id = self.member_id

        org_id = self.org_id

        role = self.role

        user_id = self.user_id

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "joinedAt": joined_at,
                "memberId": member_id,
                "orgId": org_id,
                "role": role,
                "userId": user_id,
            }
        )
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        joined_at = d.pop("joinedAt")

        member_id = d.pop("memberId")

        org_id = d.pop("orgId")

        role = d.pop("role")

        user_id = d.pop("userId")

        def _parse_app_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                app_ids_type_0 = cast(list[str], data)

                return app_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        app_ids = _parse_app_ids(d.pop("appIds", UNSET))

        email = d.pop("email", UNSET)

        member_dto = cls(
            joined_at=joined_at,
            member_id=member_id,
            org_id=org_id,
            role=role,
            user_id=user_id,
            app_ids=app_ids,
            email=email,
        )

        return member_dto
