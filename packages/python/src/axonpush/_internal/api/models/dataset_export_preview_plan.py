from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportPreviewPlan")


@_attrs_define
class DatasetExportPreviewPlan:
    """
    Attributes:
        candidates (int):
        candidates_capped (bool):
        sample (int): Candidates the preview reads at most
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    candidates: int
    candidates_capped: bool
    sample: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        candidates = self.candidates

        candidates_capped = self.candidates_capped

        sample = self.sample

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "candidates": candidates,
                "candidatesCapped": candidates_capped,
                "sample": sample,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        candidates = d.pop("candidates")

        candidates_capped = d.pop("candidatesCapped")

        sample = d.pop("sample")

        schema = d.pop("$schema", UNSET)

        dataset_export_preview_plan = cls(
            candidates=candidates,
            candidates_capped=candidates_capped,
            sample=sample,
            schema=schema,
        )

        return dataset_export_preview_plan
