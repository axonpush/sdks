from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.component_change_kind import ComponentChangeKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="ComponentChange")


@_attrs_define
class ComponentChange:
    """
    Attributes:
        added (list[str] | None):
        kind (ComponentChangeKind):
        removed (list[str] | None):
    """

    added: list[str] | None
    kind: ComponentChangeKind
    removed: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        added: list[str] | None
        if isinstance(self.added, list):
            added = self.added

        else:
            added = self.added

        kind = self.kind.value

        removed: list[str] | None
        if isinstance(self.removed, list):
            removed = self.removed

        else:
            removed = self.removed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "added": added,
                "kind": kind,
                "removed": removed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_added(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                added_type_0 = cast(list[str], data)

                return added_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        added = _parse_added(d.pop("added"))

        kind = ComponentChangeKind(d.pop("kind"))

        def _parse_removed(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                removed_type_0 = cast(list[str], data)

                return removed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        removed = _parse_removed(d.pop("removed"))

        component_change = cls(
            added=added,
            kind=kind,
            removed=removed,
        )

        return component_change
