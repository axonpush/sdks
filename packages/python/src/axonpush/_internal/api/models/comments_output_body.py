from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.comment_dto import CommentDTO


T = TypeVar("T", bound="CommentsOutputBody")


@_attrs_define
class CommentsOutputBody:
    """
    Attributes:
        comments (list[CommentDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    comments: list[CommentDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.comment_dto import CommentDTO

        comments: list[dict[str, Any]] | None
        if isinstance(self.comments, list):
            comments = []
            for comments_type_0_item_data in self.comments:
                comments_type_0_item = comments_type_0_item_data.to_dict()
                comments.append(comments_type_0_item)

        else:
            comments = self.comments

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "comments": comments,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.comment_dto import CommentDTO

        d = dict(src_dict)

        def _parse_comments(data: object) -> list[CommentDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                comments_type_0 = []
                _comments_type_0 = data
                for comments_type_0_item_data in _comments_type_0:
                    comments_type_0_item = CommentDTO.from_dict(
                        comments_type_0_item_data
                    )

                    comments_type_0.append(comments_type_0_item)

                return comments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CommentDTO] | None, data)

        comments = _parse_comments(d.pop("comments"))

        schema = d.pop("$schema", UNSET)

        comments_output_body = cls(
            comments=comments,
            schema=schema,
        )

        return comments_output_body
