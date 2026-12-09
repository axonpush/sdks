from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.activity_attribute_role import ActivityAttributeRole
from ..models.activity_attribute_type import ActivityAttributeType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ActivityAttribute")


@_attrs_define
class ActivityAttribute:
    """
    Attributes:
        key (str): Stable attribute key sent in observation attributes and stored on entities
        type_ (ActivityAttributeType): duration is milliseconds; time is RFC 3339; ref is an opaque identifier
        cancelled (list[str] | None | Unset): Outcome values that mean the work was cancelled; default cancelled and
            canceled
        description (str | Unset):
        entity (str | Unset): For a ref: the entity type it points at (used for linking and erasure)
        expected (list[str] | None | Unset): Values that mean an expected unsuccessful result, such as a validation
            error or an expected denial. On the outcome attribute, or on the reason attribute of a rate view; rate views
            report them apart from unexpected failures
        failure (list[str] | None | Unset): Outcome values that count as failures
        internal (bool | Unset): Bookkeeping shown only under technical details, for an attribute that also holds
            another role
        label (str | Unset):
        max_length (int | Unset): For text: maximum length in bytes, default 200; above 1000 needs multiline
        multiline (bool | Unset): For text: line breaks are allowed, for message bodies and other content
        multiple (bool | Unset): For a ref: the value is a list of up to 20 identifiers
        pending (list[str] | None | Unset): Outcome values that mean the work is still in progress
        personal (bool | Unset): Personal data: visible to members of the organisation, masked for API keys without
            profiles:read
        role (ActivityAttributeRole | Unset): Product meaning that generic views, analytics and alerts read through.
            expected_duration is in seconds. internal marks bookkeeping shown only under technical details; several
            attributes may hold it.
        scope (bool | Unset): A scoping key: access grants may restrict members and API keys to records carrying listed
            values of this attribute (for example a company ref)
        values (list[str] | None | Unset): Allowed values for an enum
    """

    key: str
    type_: ActivityAttributeType
    cancelled: list[str] | None | Unset = UNSET
    description: str | Unset = UNSET
    entity: str | Unset = UNSET
    expected: list[str] | None | Unset = UNSET
    failure: list[str] | None | Unset = UNSET
    internal: bool | Unset = UNSET
    label: str | Unset = UNSET
    max_length: int | Unset = UNSET
    multiline: bool | Unset = UNSET
    multiple: bool | Unset = UNSET
    pending: list[str] | None | Unset = UNSET
    personal: bool | Unset = UNSET
    role: ActivityAttributeRole | Unset = UNSET
    scope: bool | Unset = UNSET
    values: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        type_ = self.type_.value

        cancelled: list[str] | None | Unset
        if isinstance(self.cancelled, Unset):
            cancelled = UNSET
        elif isinstance(self.cancelled, list):
            cancelled = self.cancelled

        else:
            cancelled = self.cancelled

        description = self.description

        entity = self.entity

        expected: list[str] | None | Unset
        if isinstance(self.expected, Unset):
            expected = UNSET
        elif isinstance(self.expected, list):
            expected = self.expected

        else:
            expected = self.expected

        failure: list[str] | None | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        elif isinstance(self.failure, list):
            failure = self.failure

        else:
            failure = self.failure

        internal = self.internal

        label = self.label

        max_length = self.max_length

        multiline = self.multiline

        multiple = self.multiple

        pending: list[str] | None | Unset
        if isinstance(self.pending, Unset):
            pending = UNSET
        elif isinstance(self.pending, list):
            pending = self.pending

        else:
            pending = self.pending

        personal = self.personal

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        scope = self.scope

        values: list[str] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, list):
            values = self.values

        else:
            values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "type": type_,
            }
        )
        if cancelled is not UNSET:
            field_dict["cancelled"] = cancelled
        if description is not UNSET:
            field_dict["description"] = description
        if entity is not UNSET:
            field_dict["entity"] = entity
        if expected is not UNSET:
            field_dict["expected"] = expected
        if failure is not UNSET:
            field_dict["failure"] = failure
        if internal is not UNSET:
            field_dict["internal"] = internal
        if label is not UNSET:
            field_dict["label"] = label
        if max_length is not UNSET:
            field_dict["maxLength"] = max_length
        if multiline is not UNSET:
            field_dict["multiline"] = multiline
        if multiple is not UNSET:
            field_dict["multiple"] = multiple
        if pending is not UNSET:
            field_dict["pending"] = pending
        if personal is not UNSET:
            field_dict["personal"] = personal
        if role is not UNSET:
            field_dict["role"] = role
        if scope is not UNSET:
            field_dict["scope"] = scope
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        type_ = ActivityAttributeType(d.pop("type"))

        def _parse_cancelled(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cancelled_type_0 = cast(list[str], data)

                return cancelled_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cancelled = _parse_cancelled(d.pop("cancelled", UNSET))

        description = d.pop("description", UNSET)

        entity = d.pop("entity", UNSET)

        def _parse_expected(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expected_type_0 = cast(list[str], data)

                return expected_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        expected = _parse_expected(d.pop("expected", UNSET))

        def _parse_failure(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                failure_type_0 = cast(list[str], data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        internal = d.pop("internal", UNSET)

        label = d.pop("label", UNSET)

        max_length = d.pop("maxLength", UNSET)

        multiline = d.pop("multiline", UNSET)

        multiple = d.pop("multiple", UNSET)

        def _parse_pending(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                pending_type_0 = cast(list[str], data)

                return pending_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        pending = _parse_pending(d.pop("pending", UNSET))

        personal = d.pop("personal", UNSET)

        _role = d.pop("role", UNSET)
        role: ActivityAttributeRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = ActivityAttributeRole(_role)

        scope = d.pop("scope", UNSET)

        def _parse_values(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = cast(list[str], data)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))

        activity_attribute = cls(
            key=key,
            type_=type_,
            cancelled=cancelled,
            description=description,
            entity=entity,
            expected=expected,
            failure=failure,
            internal=internal,
            label=label,
            max_length=max_length,
            multiline=multiline,
            multiple=multiple,
            pending=pending,
            personal=personal,
            role=role,
            scope=scope,
            values=values,
        )

        return activity_attribute
