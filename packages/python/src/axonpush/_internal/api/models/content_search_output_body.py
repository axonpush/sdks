from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.content_match import ContentMatch


T = TypeVar("T", bound="ContentSearchOutputBody")


@_attrs_define
class ContentSearchOutputBody:
    """
    Attributes:
        matches (list[ContentMatch] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    matches: list[ContentMatch] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.content_match import ContentMatch

        matches: list[dict[str, Any]] | None
        if isinstance(self.matches, list):
            matches = []
            for matches_type_0_item_data in self.matches:
                matches_type_0_item = matches_type_0_item_data.to_dict()
                matches.append(matches_type_0_item)

        else:
            matches = self.matches

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "matches": matches,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_match import ContentMatch

        d = dict(src_dict)

        def _parse_matches(data: object) -> list[ContentMatch] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                matches_type_0 = []
                _matches_type_0 = data
                for matches_type_0_item_data in _matches_type_0:
                    matches_type_0_item = ContentMatch.from_dict(
                        matches_type_0_item_data
                    )

                    matches_type_0.append(matches_type_0_item)

                return matches_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContentMatch] | None, data)

        matches = _parse_matches(d.pop("matches"))

        schema = d.pop("$schema", UNSET)

        content_search_output_body = cls(
            matches=matches,
            schema=schema,
        )

        return content_search_output_body
