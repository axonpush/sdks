from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.comment_anchor import CommentAnchor


T = TypeVar("T", bound="CommentDTO")


@_attrs_define
class CommentDTO:
    """
    Attributes:
        author_id (str):
        body (str):
        created_at (str):
        id (str):
        resolved (bool):
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        anchor (CommentAnchor | Unset):
        session_id (str | Unset):
        span_id (str | Unset):
        trace_id (str | Unset):
    """

    author_id: str
    body: str
    created_at: str
    id: str
    resolved: bool
    updated_at: str
    schema: str | Unset = UNSET
    anchor: CommentAnchor | Unset = UNSET
    session_id: str | Unset = UNSET
    span_id: str | Unset = UNSET
    trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.comment_anchor import CommentAnchor

        author_id = self.author_id

        body = self.body

        created_at = self.created_at

        id = self.id

        resolved = self.resolved

        updated_at = self.updated_at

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
                "authorId": author_id,
                "body": body,
                "createdAt": created_at,
                "id": id,
                "resolved": resolved,
                "updatedAt": updated_at,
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
        author_id = d.pop("authorId")

        body = d.pop("body")

        created_at = d.pop("createdAt")

        id = d.pop("id")

        resolved = d.pop("resolved")

        updated_at = d.pop("updatedAt")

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

        comment_dto = cls(
            author_id=author_id,
            body=body,
            created_at=created_at,
            id=id,
            resolved=resolved,
            updated_at=updated_at,
            schema=schema,
            anchor=anchor,
            session_id=session_id,
            span_id=span_id,
            trace_id=trace_id,
        )

        return comment_dto
