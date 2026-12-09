from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.experiment_result_dto import ExperimentResultDTO


T = TypeVar("T", bound="CompareRowResults")


@_attrs_define
class CompareRowResults:
    """ """

    additional_properties: dict[str, ExperimentResultDTO] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.experiment_result_dto import ExperimentResultDTO

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experiment_result_dto import ExperimentResultDTO

        d = dict(src_dict)
        compare_row_results = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ExperimentResultDTO.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        compare_row_results.additional_properties = additional_properties
        return compare_row_results

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ExperimentResultDTO:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ExperimentResultDTO) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
