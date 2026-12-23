from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportScoreGate")


@_attrs_define
class DatasetExportScoreGate:
    """
    Attributes:
        min_ (float):
        name (str): Score name, in any letter case
    """

    min_: float
    name: str

    def to_dict(self) -> dict[str, Any]:
        min_ = self.min_

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "min": min_,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_ = d.pop("min")

        name = d.pop("name")

        dataset_export_score_gate = cls(
            min_=min_,
            name=name,
        )

        return dataset_export_score_gate
