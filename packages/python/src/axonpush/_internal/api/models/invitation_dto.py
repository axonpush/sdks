from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InvitationDTO")


@_attrs_define
class InvitationDTO:
    """
    Attributes:
        code (str):
        created_at (str):
        invitation_id (str):
        invite_role (str):
        invited_email (str):
        org_id (str):
        status (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        app_ids (list[str] | None | Unset): Applications a client invitation grants
        expires_at (str | Unset):
        inviter_id (str | Unset):
    """

    code: str
    created_at: str
    invitation_id: str
    invite_role: str
    invited_email: str
    org_id: str
    status: str
    schema: str | Unset = UNSET
    app_ids: list[str] | None | Unset = UNSET
    expires_at: str | Unset = UNSET
    inviter_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        created_at = self.created_at

        invitation_id = self.invitation_id

        invite_role = self.invite_role

        invited_email = self.invited_email

        org_id = self.org_id

        status = self.status

        schema = self.schema

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        expires_at = self.expires_at

        inviter_id = self.inviter_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "createdAt": created_at,
                "invitationId": invitation_id,
                "inviteRole": invite_role,
                "invitedEmail": invited_email,
                "orgId": org_id,
                "status": status,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if inviter_id is not UNSET:
            field_dict["inviterId"] = inviter_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        created_at = d.pop("createdAt")

        invitation_id = d.pop("invitationId")

        invite_role = d.pop("inviteRole")

        invited_email = d.pop("invitedEmail")

        org_id = d.pop("orgId")

        status = d.pop("status")

        schema = d.pop("$schema", UNSET)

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

        expires_at = d.pop("expiresAt", UNSET)

        inviter_id = d.pop("inviterId", UNSET)

        invitation_dto = cls(
            code=code,
            created_at=created_at,
            invitation_id=invitation_id,
            invite_role=invite_role,
            invited_email=invited_email,
            org_id=org_id,
            status=status,
            schema=schema,
            app_ids=app_ids,
            expires_at=expires_at,
            inviter_id=inviter_id,
        )

        return invitation_dto
