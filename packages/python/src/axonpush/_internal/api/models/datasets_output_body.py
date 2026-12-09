from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_dto import DatasetDTO


T = TypeVar("T", bound="DatasetsOutputBody")


@_attrs_define
class DatasetsOutputBody:
    """
    Attributes:
        datasets (list[DatasetDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    datasets: list[DatasetDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_dto import DatasetDTO

        datasets: list[dict[str, Any]] | None
        if isinstance(self.datasets, list):
            datasets = []
            for datasets_type_0_item_data in self.datasets:
                datasets_type_0_item = datasets_type_0_item_data.to_dict()
                datasets.append(datasets_type_0_item)

        else:
            datasets = self.datasets

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "datasets": datasets,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_dto import DatasetDTO

        d = dict(src_dict)

        def _parse_datasets(data: object) -> list[DatasetDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                datasets_type_0 = []
                _datasets_type_0 = data
                for datasets_type_0_item_data in _datasets_type_0:
                    datasets_type_0_item = DatasetDTO.from_dict(
                        datasets_type_0_item_data
                    )

                    datasets_type_0.append(datasets_type_0_item)

                return datasets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetDTO] | None, data)

        datasets = _parse_datasets(d.pop("datasets"))

        schema = d.pop("$schema", UNSET)

        datasets_output_body = cls(
            datasets=datasets,
            schema=schema,
        )

        return datasets_output_body
