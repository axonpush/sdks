from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeidModelSummary")


@_attrs_define
class DeidModelSummary:
    """
    Attributes:
        status (str): off, applied, partial or skipped
        coverage (float | Unset): Share of the text the model checked, 0 to 1
        model (str | Unset):
        reason (str | Unset):
    """

    status: str
    coverage: float | Unset = UNSET
    model: str | Unset = UNSET
    reason: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        coverage = self.coverage

        model = self.model

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
            }
        )
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if model is not UNSET:
            field_dict["model"] = model
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        coverage = d.pop("coverage", UNSET)

        model = d.pop("model", UNSET)

        reason = d.pop("reason", UNSET)

        deid_model_summary = cls(
            status=status,
            coverage=coverage,
            model=model,
            reason=reason,
        )

        return deid_model_summary
