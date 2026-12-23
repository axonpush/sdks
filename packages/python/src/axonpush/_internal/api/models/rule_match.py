from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RuleMatch")


@_attrs_define
class RuleMatch:
    """
    Attributes:
        body_prefix (str | Unset): Start of a log's message; matches logs only
        operation (str | Unset): Operation or span name, exact or a prefix ending in *
        route (str | Unset): HTTP route or path, exact or a prefix ending in *
        service (str | Unset): Service name the event declares, exact or a prefix ending in *. An SDK or Sentry event
            that declares none is matched by its app's name, even when it is later shown under the service that traced it
    """

    body_prefix: str | Unset = UNSET
    operation: str | Unset = UNSET
    route: str | Unset = UNSET
    service: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        body_prefix = self.body_prefix

        operation = self.operation

        route = self.route

        service = self.service

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if body_prefix is not UNSET:
            field_dict["bodyPrefix"] = body_prefix
        if operation is not UNSET:
            field_dict["operation"] = operation
        if route is not UNSET:
            field_dict["route"] = route
        if service is not UNSET:
            field_dict["service"] = service

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        body_prefix = d.pop("bodyPrefix", UNSET)

        operation = d.pop("operation", UNSET)

        route = d.pop("route", UNSET)

        service = d.pop("service", UNSET)

        rule_match = cls(
            body_prefix=body_prefix,
            operation=operation,
            route=route,
            service=service,
        )

        return rule_match
