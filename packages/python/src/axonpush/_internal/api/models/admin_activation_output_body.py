from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.admin_activation_by_type import AdminActivationByType
    from ..models.admin_activation_funnel import AdminActivationFunnel
    from ..models.key_count import KeyCount


T = TypeVar("T", bound="AdminActivationOutputBody")


@_attrs_define
class AdminActivationOutputBody:
    """
    Attributes:
        account_types (list[KeyCount] | None): Organisations created in the window per account type; an empty key means
            not answered
        by_account_type (list[AdminActivationByType] | None): The funnel split by the organisation's account type
        days (int):
        funnel (AdminActivationFunnel):
        heard_from (list[KeyCount] | None): Sign-up attribution answers from users created in the window; an empty key
            means not answered
        since (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    account_types: list[KeyCount] | None
    by_account_type: list[AdminActivationByType] | None
    days: int
    funnel: AdminActivationFunnel
    heard_from: list[KeyCount] | None
    since: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.admin_activation_by_type import AdminActivationByType
        from ..models.admin_activation_funnel import AdminActivationFunnel
        from ..models.key_count import KeyCount

        account_types: list[dict[str, Any]] | None
        if isinstance(self.account_types, list):
            account_types = []
            for account_types_type_0_item_data in self.account_types:
                account_types_type_0_item = account_types_type_0_item_data.to_dict()
                account_types.append(account_types_type_0_item)

        else:
            account_types = self.account_types

        by_account_type: list[dict[str, Any]] | None
        if isinstance(self.by_account_type, list):
            by_account_type = []
            for by_account_type_type_0_item_data in self.by_account_type:
                by_account_type_type_0_item = by_account_type_type_0_item_data.to_dict()
                by_account_type.append(by_account_type_type_0_item)

        else:
            by_account_type = self.by_account_type

        days = self.days

        funnel = self.funnel.to_dict()

        heard_from: list[dict[str, Any]] | None
        if isinstance(self.heard_from, list):
            heard_from = []
            for heard_from_type_0_item_data in self.heard_from:
                heard_from_type_0_item = heard_from_type_0_item_data.to_dict()
                heard_from.append(heard_from_type_0_item)

        else:
            heard_from = self.heard_from

        since = self.since

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "accountTypes": account_types,
                "byAccountType": by_account_type,
                "days": days,
                "funnel": funnel,
                "heardFrom": heard_from,
                "since": since,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.admin_activation_by_type import AdminActivationByType
        from ..models.admin_activation_funnel import AdminActivationFunnel
        from ..models.key_count import KeyCount

        d = dict(src_dict)

        def _parse_account_types(data: object) -> list[KeyCount] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_types_type_0 = []
                _account_types_type_0 = data
                for account_types_type_0_item_data in _account_types_type_0:
                    account_types_type_0_item = KeyCount.from_dict(
                        account_types_type_0_item_data
                    )

                    account_types_type_0.append(account_types_type_0_item)

                return account_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyCount] | None, data)

        account_types = _parse_account_types(d.pop("accountTypes"))

        def _parse_by_account_type(data: object) -> list[AdminActivationByType] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_account_type_type_0 = []
                _by_account_type_type_0 = data
                for by_account_type_type_0_item_data in _by_account_type_type_0:
                    by_account_type_type_0_item = AdminActivationByType.from_dict(
                        by_account_type_type_0_item_data
                    )

                    by_account_type_type_0.append(by_account_type_type_0_item)

                return by_account_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AdminActivationByType] | None, data)

        by_account_type = _parse_by_account_type(d.pop("byAccountType"))

        days = d.pop("days")

        funnel = AdminActivationFunnel.from_dict(d.pop("funnel"))

        def _parse_heard_from(data: object) -> list[KeyCount] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                heard_from_type_0 = []
                _heard_from_type_0 = data
                for heard_from_type_0_item_data in _heard_from_type_0:
                    heard_from_type_0_item = KeyCount.from_dict(
                        heard_from_type_0_item_data
                    )

                    heard_from_type_0.append(heard_from_type_0_item)

                return heard_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyCount] | None, data)

        heard_from = _parse_heard_from(d.pop("heardFrom"))

        since = d.pop("since")

        schema = d.pop("$schema", UNSET)

        admin_activation_output_body = cls(
            account_types=account_types,
            by_account_type=by_account_type,
            days=days,
            funnel=funnel,
            heard_from=heard_from,
            since=since,
            schema=schema,
        )

        return admin_activation_output_body
