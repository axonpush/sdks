from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deid_model_pass import DeidModelPass
    from ..models.deid_pattern import DeidPattern
    from ..models.deid_profile_actions import DeidProfileActions


T = TypeVar("T", bound="DeidProfile")


@_attrs_define
class DeidProfile:
    """
    Attributes:
        enabled (bool):
        llm (DeidModelPass):
        actions (DeidProfileActions | Unset): Category to keep, remove or pseudonymise; missing categories use their
            default
        companies (list[str] | None | Unset): Company names to always treat as companies
        names (list[str] | None | Unset): People's names to always treat as names
        patterns (list[DeidPattern] | None | Unset):
    """

    enabled: bool
    llm: DeidModelPass
    actions: DeidProfileActions | Unset = UNSET
    companies: list[str] | None | Unset = UNSET
    names: list[str] | None | Unset = UNSET
    patterns: list[DeidPattern] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.deid_model_pass import DeidModelPass
        from ..models.deid_pattern import DeidPattern
        from ..models.deid_profile_actions import DeidProfileActions

        enabled = self.enabled

        llm = self.llm.to_dict()

        actions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.actions, Unset):
            actions = self.actions.to_dict()

        companies: list[str] | None | Unset
        if isinstance(self.companies, Unset):
            companies = UNSET
        elif isinstance(self.companies, list):
            companies = self.companies

        else:
            companies = self.companies

        names: list[str] | None | Unset
        if isinstance(self.names, Unset):
            names = UNSET
        elif isinstance(self.names, list):
            names = self.names

        else:
            names = self.names

        patterns: list[dict[str, Any]] | None | Unset
        if isinstance(self.patterns, Unset):
            patterns = UNSET
        elif isinstance(self.patterns, list):
            patterns = []
            for patterns_type_0_item_data in self.patterns:
                patterns_type_0_item = patterns_type_0_item_data.to_dict()
                patterns.append(patterns_type_0_item)

        else:
            patterns = self.patterns

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "llm": llm,
            }
        )
        if actions is not UNSET:
            field_dict["actions"] = actions
        if companies is not UNSET:
            field_dict["companies"] = companies
        if names is not UNSET:
            field_dict["names"] = names
        if patterns is not UNSET:
            field_dict["patterns"] = patterns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deid_model_pass import DeidModelPass
        from ..models.deid_pattern import DeidPattern
        from ..models.deid_profile_actions import DeidProfileActions

        d = dict(src_dict)
        enabled = d.pop("enabled")

        llm = DeidModelPass.from_dict(d.pop("llm"))

        _actions = d.pop("actions", UNSET)
        actions: DeidProfileActions | Unset
        if isinstance(_actions, Unset):
            actions = UNSET
        else:
            actions = DeidProfileActions.from_dict(_actions)

        def _parse_companies(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                companies_type_0 = cast(list[str], data)

                return companies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        companies = _parse_companies(d.pop("companies", UNSET))

        def _parse_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                names_type_0 = cast(list[str], data)

                return names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        names = _parse_names(d.pop("names", UNSET))

        def _parse_patterns(data: object) -> list[DeidPattern] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                patterns_type_0 = []
                _patterns_type_0 = data
                for patterns_type_0_item_data in _patterns_type_0:
                    patterns_type_0_item = DeidPattern.from_dict(
                        patterns_type_0_item_data
                    )

                    patterns_type_0.append(patterns_type_0_item)

                return patterns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeidPattern] | None | Unset, data)

        patterns = _parse_patterns(d.pop("patterns", UNSET))

        deid_profile = cls(
            enabled=enabled,
            llm=llm,
            actions=actions,
            companies=companies,
            names=names,
            patterns=patterns,
        )

        return deid_profile
