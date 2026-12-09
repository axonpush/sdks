from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PreviewInputBody")


@_attrs_define
class PreviewInputBody:
    """
    Attributes:
        text (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        detectors (list[str] | None | Unset): Detectors to apply; all when omitted
    """

    text: str
    schema: str | Unset = UNSET
    detectors: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        schema = self.schema

        detectors: list[str] | None | Unset
        if isinstance(self.detectors, Unset):
            detectors = UNSET
        elif isinstance(self.detectors, list):
            detectors = self.detectors

        else:
            detectors = self.detectors

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "text": text,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if detectors is not UNSET:
            field_dict["detectors"] = detectors

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        text = d.pop("text")

        schema = d.pop("$schema", UNSET)

        def _parse_detectors(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                detectors_type_0 = cast(list[str], data)

                return detectors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        detectors = _parse_detectors(d.pop("detectors", UNSET))

        preview_input_body = cls(
            text=text,
            schema=schema,
            detectors=detectors,
        )

        return preview_input_body
