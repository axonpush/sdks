from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_decision_decision import KeyDecisionDecision
from ..types import UNSET, Unset

T = TypeVar("T", bound="KeyDecision")


@_attrs_define
class KeyDecision:
    """
    Attributes:
        decision (KeyDecisionDecision):
        key_id (str):
        to_user_id (str | Unset): Owner or admin who takes over the key; required for transfer
    """

    decision: KeyDecisionDecision
    key_id: str
    to_user_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        decision = self.decision.value

        key_id = self.key_id

        to_user_id = self.to_user_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "decision": decision,
                "keyId": key_id,
            }
        )
        if to_user_id is not UNSET:
            field_dict["toUserId"] = to_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        decision = KeyDecisionDecision(d.pop("decision"))

        key_id = d.pop("keyId")

        to_user_id = d.pop("toUserId", UNSET)

        key_decision = cls(
            decision=decision,
            key_id=key_id,
            to_user_id=to_user_id,
        )

        return key_decision
