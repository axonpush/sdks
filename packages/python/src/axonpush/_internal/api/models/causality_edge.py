from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CausalityEdge")


@_attrs_define
class CausalityEdge:
    """
    Attributes:
        from_ (str): The earlier trace: the cause
        kind (str): caused_by, reply_to, job_origin, inbound_client or link
        to (str): The later trace: the effect
        from_span_id (str | Unset): The span in the cause that the link points to
        to_span_id (str | Unset): The span in the effect that holds the link
    """

    from_: str
    kind: str
    to: str
    from_span_id: str | Unset = UNSET
    to_span_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        kind = self.kind

        to = self.to

        from_span_id = self.from_span_id

        to_span_id = self.to_span_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from": from_,
                "kind": kind,
                "to": to,
            }
        )
        if from_span_id is not UNSET:
            field_dict["fromSpanId"] = from_span_id
        if to_span_id is not UNSET:
            field_dict["toSpanId"] = to_span_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = d.pop("from")

        kind = d.pop("kind")

        to = d.pop("to")

        from_span_id = d.pop("fromSpanId", UNSET)

        to_span_id = d.pop("toSpanId", UNSET)

        causality_edge = cls(
            from_=from_,
            kind=kind,
            to=to,
            from_span_id=from_span_id,
            to_span_id=to_span_id,
        )

        return causality_edge
