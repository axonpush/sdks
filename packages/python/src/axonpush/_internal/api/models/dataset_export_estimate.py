from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportEstimate")


@_attrs_define
class DatasetExportEstimate:
    """
    Attributes:
        bytes_ (int):
        candidates (int):
        candidates_capped (bool):
        passed (int):
        records (int):
        scanned (int):
    """

    bytes_: int
    candidates: int
    candidates_capped: bool
    passed: int
    records: int
    scanned: int

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        candidates = self.candidates

        candidates_capped = self.candidates_capped

        passed = self.passed

        records = self.records

        scanned = self.scanned

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "candidates": candidates,
                "candidatesCapped": candidates_capped,
                "passed": passed,
                "records": records,
                "scanned": scanned,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        candidates = d.pop("candidates")

        candidates_capped = d.pop("candidatesCapped")

        passed = d.pop("passed")

        records = d.pop("records")

        scanned = d.pop("scanned")

        dataset_export_estimate = cls(
            bytes_=bytes_,
            candidates=candidates,
            candidates_capped=candidates_capped,
            passed=passed,
            records=records,
            scanned=scanned,
        )

        return dataset_export_estimate
