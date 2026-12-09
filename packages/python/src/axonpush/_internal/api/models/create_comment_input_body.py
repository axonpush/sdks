from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.comment_anchor import CommentAnchor


T = TypeVar("T", bound="CreateCommentInputBody")


@_attrs_define
class CreateCommentInputBody:
    """
    Attributes:
        body (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        anchor (CommentAnchor | Unset):
        session_id (str | Unset):
        span_id (str | Unset):
        trace_id (str | Unset):
    """

    body: str
    schema: str | Unset = UNSET
    anchor: CommentAnchor | Unset = UNSET
    session_id: str | Unset = UNSET
    span_id: str | Unset = UNSET
    trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.comment_anchor import CommentAnchor

        body = self.body

        schema = self.schema

        anchor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.anchor, Unset):
            anchor = self.anchor.to_dict()

        session_id = self.session_id

        span_id = self.span_id

        trace_id = self.trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if anchor is not UNSET:
            field_dict["anchor"] = anchor
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.comment_anchor import CommentAnchor

        d = dict(src_dict)
        body = d.pop("body")

        schema = d.pop("$schema", UNSET)

        _anchor = d.pop("anchor", UNSET)
        anchor: CommentAnchor | Unset
        if isinstance(_anchor, Unset):
            anchor = UNSET
        else:
            anchor = CommentAnchor.from_dict(_anchor)

        session_id = d.pop("sessionId", UNSET)

        span_id = d.pop("spanId", UNSET)

        trace_id = d.pop("traceId", UNSET)

        create_comment_input_body = cls(
            body=body,
            schema=schema,
            anchor=anchor,
            session_id=session_id,
            span_id=span_id,
            trace_id=trace_id,
        )

        return create_comment_input_body
