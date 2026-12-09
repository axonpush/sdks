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
        config_id (str | Unset):
        name (str | Unset): Score name, when not using a configuration
    """

    min_: float
    config_id: str | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        min_ = self.min_

        config_id = self.config_id

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "min": min_,
            }
        )
        if config_id is not UNSET:
            field_dict["configId"] = config_id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_ = d.pop("min")

        config_id = d.pop("configId", UNSET)

        name = d.pop("name", UNSET)

        dataset_export_score_gate = cls(
            min_=min_,
            config_id=config_id,
            name=name,
        )

        return dataset_export_score_gate
