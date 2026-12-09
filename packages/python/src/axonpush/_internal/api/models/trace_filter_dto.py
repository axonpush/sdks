from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceFilterDTO")


@_attrs_define
class TraceFilterDTO:
    """
    Attributes:
        from_ (datetime.datetime):
        q (str): Trace list filter-bar expression
        to (datetime.datetime):
        environment (str | Unset):
    """

    from_: datetime.datetime
    q: str
    to: datetime.datetime
    environment: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_.isoformat()

        q = self.q

        to = self.to.isoformat()

        environment = self.environment

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from": from_,
                "q": q,
                "to": to,
            }
        )
        if environment is not UNSET:
            field_dict["environment"] = environment

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = isoparse(d.pop("from"))

        q = d.pop("q")

        to = isoparse(d.pop("to"))

        environment = d.pop("environment", UNSET)

        trace_filter_dto = cls(
            from_=from_,
            q=q,
            to=to,
            environment=environment,
        )

        return trace_filter_dto
