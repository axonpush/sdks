from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rule_match_preset import RuleMatchPreset
from ..types import UNSET, Unset

T = TypeVar("T", bound="RuleMatch")


@_attrs_define
class RuleMatch:
    """
    Attributes:
        body_prefix (str | Unset): Start of a log's message; matches logs only
        operation (str | Unset): Operation or span name, exact or a prefix ending in *
        preset (RuleMatchPreset | Unset): Ready-made matcher from ingestRules.presets
        route (str | Unset): HTTP route or path, exact or a prefix ending in *
        service (str | Unset): Service name the event declares, exact or a prefix ending in *. An SDK or Sentry event
            that declares none is matched by its app's name, even when it is later shown under the service that traced it
    """

    body_prefix: str | Unset = UNSET
    operation: str | Unset = UNSET
    preset: RuleMatchPreset | Unset = UNSET
    route: str | Unset = UNSET
    service: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        body_prefix = self.body_prefix

        operation = self.operation

        preset: str | Unset = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset.value

        route = self.route

        service = self.service

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if body_prefix is not UNSET:
            field_dict["bodyPrefix"] = body_prefix
        if operation is not UNSET:
            field_dict["operation"] = operation
        if preset is not UNSET:
            field_dict["preset"] = preset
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

        _preset = d.pop("preset", UNSET)
        preset: RuleMatchPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = RuleMatchPreset(_preset)

        route = d.pop("route", UNSET)

        service = d.pop("service", UNSET)

        rule_match = cls(
            body_prefix=body_prefix,
            operation=operation,
            preset=preset,
            route=route,
            service=service,
        )

        return rule_match
