from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prompt_span import PromptSpan


T = TypeVar("T", bound="PromptSpansOutputBody")


@_attrs_define
class PromptSpansOutputBody:
    """
    Attributes:
        spans (list[PromptSpan] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    spans: list[PromptSpan] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.prompt_span import PromptSpan

        spans: list[dict[str, Any]] | None
        if isinstance(self.spans, list):
            spans = []
            for spans_type_0_item_data in self.spans:
                spans_type_0_item = spans_type_0_item_data.to_dict()
                spans.append(spans_type_0_item)

        else:
            spans = self.spans

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spans": spans,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prompt_span import PromptSpan

        d = dict(src_dict)

        def _parse_spans(data: object) -> list[PromptSpan] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                spans_type_0 = []
                _spans_type_0 = data
                for spans_type_0_item_data in _spans_type_0:
                    spans_type_0_item = PromptSpan.from_dict(spans_type_0_item_data)

                    spans_type_0.append(spans_type_0_item)

                return spans_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PromptSpan] | None, data)

        spans = _parse_spans(d.pop("spans"))

        schema = d.pop("$schema", UNSET)

        prompt_spans_output_body = cls(
            spans=spans,
            schema=schema,
        )

        return prompt_spans_output_body
