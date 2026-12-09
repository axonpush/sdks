from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.disposition_request_state import DispositionRequestState
from ..types import UNSET, Unset

T = TypeVar("T", bound="DispositionRequest")


@_attrs_define
class DispositionRequest:
    """
    Attributes:
        reason (str):
        state (DispositionRequestState): waived and cancelled take the obligation out of the counts; the verdict itself
            never changes
        schema (str | Unset): A URL to the JSON Schema for this object.
        actor (str | Unset): Ignored: the server records the authenticated caller
        at (datetime.datetime | Unset): Ignored: the server records when it stored the disposition
        owner (str | Unset):
    """

    reason: str
    state: DispositionRequestState
    schema: str | Unset = UNSET
    actor: str | Unset = UNSET
    at: datetime.datetime | Unset = UNSET
    owner: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        state = self.state.value

        schema = self.schema

        actor = self.actor

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        owner = self.owner

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reason": reason,
                "state": state,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if actor is not UNSET:
            field_dict["actor"] = actor
        if at is not UNSET:
            field_dict["at"] = at
        if owner is not UNSET:
            field_dict["owner"] = owner

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        state = DispositionRequestState(d.pop("state"))

        schema = d.pop("$schema", UNSET)

        actor = d.pop("actor", UNSET)

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = isoparse(_at)

        owner = d.pop("owner", UNSET)

        disposition_request = cls(
            reason=reason,
            state=state,
            schema=schema,
            actor=actor,
            at=at,
            owner=owner,
        )

        return disposition_request
