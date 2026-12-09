from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.span_ref import SpanRef


T = TypeVar("T", bound="FromSpansInputBody")


@_attrs_define
class FromSpansInputBody:
    """
    Attributes:
        spans (list[SpanRef] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        expected_from_output (bool | Unset):
        note (str | Unset):
        use_corrections (bool | Unset):
    """

    spans: list[SpanRef] | None
    schema: str | Unset = UNSET
    expected_from_output: bool | Unset = UNSET
    note: str | Unset = UNSET
    use_corrections: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.span_ref import SpanRef

        spans: list[dict[str, Any]] | None
        if isinstance(self.spans, list):
            spans = []
            for spans_type_0_item_data in self.spans:
                spans_type_0_item = spans_type_0_item_data.to_dict()
                spans.append(spans_type_0_item)

        else:
            spans = self.spans

        schema = self.schema

        expected_from_output = self.expected_from_output

        note = self.note

        use_corrections = self.use_corrections

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spans": spans,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if expected_from_output is not UNSET:
            field_dict["expectedFromOutput"] = expected_from_output
        if note is not UNSET:
            field_dict["note"] = note
        if use_corrections is not UNSET:
            field_dict["useCorrections"] = use_corrections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.span_ref import SpanRef

        d = dict(src_dict)

        def _parse_spans(data: object) -> list[SpanRef] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                spans_type_0 = []
                _spans_type_0 = data
                for spans_type_0_item_data in _spans_type_0:
                    spans_type_0_item = SpanRef.from_dict(spans_type_0_item_data)

                    spans_type_0.append(spans_type_0_item)

                return spans_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpanRef] | None, data)

        spans = _parse_spans(d.pop("spans"))

        schema = d.pop("$schema", UNSET)

        expected_from_output = d.pop("expectedFromOutput", UNSET)

        note = d.pop("note", UNSET)

        use_corrections = d.pop("useCorrections", UNSET)

        from_spans_input_body = cls(
            spans=spans,
            schema=schema,
            expected_from_output=expected_from_output,
            note=note,
            use_corrections=use_corrections,
        )

        return from_spans_input_body
