from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.preview_output_body_detectors import PreviewOutputBodyDetectors


T = TypeVar("T", bound="PreviewOutputBody")


@_attrs_define
class PreviewOutputBody:
    """
    Attributes:
        detectors (PreviewOutputBodyDetectors):
        masked (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    detectors: PreviewOutputBodyDetectors
    masked: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.preview_output_body_detectors import PreviewOutputBodyDetectors

        detectors = self.detectors.to_dict()

        masked = self.masked

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "detectors": detectors,
                "masked": masked,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preview_output_body_detectors import PreviewOutputBodyDetectors

        d = dict(src_dict)
        detectors = PreviewOutputBodyDetectors.from_dict(d.pop("detectors"))

        masked = d.pop("masked")

        schema = d.pop("$schema", UNSET)

        preview_output_body = cls(
            detectors=detectors,
            masked=masked,
            schema=schema,
        )

        return preview_output_body
