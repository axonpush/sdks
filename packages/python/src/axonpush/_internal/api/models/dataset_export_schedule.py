from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_schedule_cadence import DatasetExportScheduleCadence
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportSchedule")


@_attrs_define
class DatasetExportSchedule:
    """
    Attributes:
        cadence (DatasetExportScheduleCadence):
        incremental (bool): Each run takes only activity after the previous run
    """

    cadence: DatasetExportScheduleCadence
    incremental: bool

    def to_dict(self) -> dict[str, Any]:
        cadence = self.cadence.value

        incremental = self.incremental

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cadence": cadence,
                "incremental": incremental,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cadence = DatasetExportScheduleCadence(d.pop("cadence"))

        incremental = d.pop("incremental")

        dataset_export_schedule = cls(
            cadence=cadence,
            incremental=incremental,
        )

        return dataset_export_schedule
