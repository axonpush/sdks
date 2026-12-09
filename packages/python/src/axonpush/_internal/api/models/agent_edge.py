from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentEdge")


@_attrs_define
class AgentEdge:
    """
    Attributes:
        count (int):
        from_ (str):
        kinds (list[str] | None):
        to (str):
    """

    count: int
    from_: str
    kinds: list[str] | None
    to: str

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        from_ = self.from_

        kinds: list[str] | None
        if isinstance(self.kinds, list):
            kinds = self.kinds

        else:
            kinds = self.kinds

        to = self.to

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "from": from_,
                "kinds": kinds,
                "to": to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        from_ = d.pop("from")

        def _parse_kinds(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                kinds_type_0 = cast(list[str], data)

                return kinds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        kinds = _parse_kinds(d.pop("kinds"))

        to = d.pop("to")

        agent_edge = cls(
            count=count,
            from_=from_,
            kinds=kinds,
            to=to,
        )

        return agent_edge
