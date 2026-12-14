from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.offboard_member_input_body_action import OffboardMemberInputBodyAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.key_decision import KeyDecision


T = TypeVar("T", bound="OffboardMemberInputBody")


@_attrs_define
class OffboardMemberInputBody:
    """
    Attributes:
        action (OffboardMemberInputBodyAction): Remove the member, or make them a client
        decisions (list[KeyDecision] | None): What happens to each of the member's API keys; keys not listed are revoked
        schema (str | Unset): A URL to the JSON Schema for this object.
        app_ids (list[str] | None | Unset): Applications the client sees; required when action is client
    """

    action: OffboardMemberInputBodyAction
    decisions: list[KeyDecision] | None
    schema: str | Unset = UNSET
    app_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.key_decision import KeyDecision

        action = self.action.value

        decisions: list[dict[str, Any]] | None
        if isinstance(self.decisions, list):
            decisions = []
            for decisions_type_0_item_data in self.decisions:
                decisions_type_0_item = decisions_type_0_item_data.to_dict()
                decisions.append(decisions_type_0_item)

        else:
            decisions = self.decisions

        schema = self.schema

        app_ids: list[str] | None | Unset
        if isinstance(self.app_ids, Unset):
            app_ids = UNSET
        elif isinstance(self.app_ids, list):
            app_ids = self.app_ids

        else:
            app_ids = self.app_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "decisions": decisions,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if app_ids is not UNSET:
            field_dict["appIds"] = app_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.key_decision import KeyDecision

        d = dict(src_dict)
        action = OffboardMemberInputBodyAction(d.pop("action"))

        def _parse_decisions(data: object) -> list[KeyDecision] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                decisions_type_0 = []
                _decisions_type_0 = data
                for decisions_type_0_item_data in _decisions_type_0:
                    decisions_type_0_item = KeyDecision.from_dict(
                        decisions_type_0_item_data
                    )

                    decisions_type_0.append(decisions_type_0_item)

                return decisions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyDecision] | None, data)

        decisions = _parse_decisions(d.pop("decisions"))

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

        offboard_member_input_body = cls(
            action=action,
            decisions=decisions,
            schema=schema,
            app_ids=app_ids,
        )

        return offboard_member_input_body
