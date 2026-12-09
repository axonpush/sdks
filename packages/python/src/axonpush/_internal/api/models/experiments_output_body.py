from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.experiment_dto import ExperimentDTO


T = TypeVar("T", bound="ExperimentsOutputBody")


@_attrs_define
class ExperimentsOutputBody:
    """
    Attributes:
        experiments (list[ExperimentDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    experiments: list[ExperimentDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.experiment_dto import ExperimentDTO

        experiments: list[dict[str, Any]] | None
        if isinstance(self.experiments, list):
            experiments = []
            for experiments_type_0_item_data in self.experiments:
                experiments_type_0_item = experiments_type_0_item_data.to_dict()
                experiments.append(experiments_type_0_item)

        else:
            experiments = self.experiments

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "experiments": experiments,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experiment_dto import ExperimentDTO

        d = dict(src_dict)

        def _parse_experiments(data: object) -> list[ExperimentDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                experiments_type_0 = []
                _experiments_type_0 = data
                for experiments_type_0_item_data in _experiments_type_0:
                    experiments_type_0_item = ExperimentDTO.from_dict(
                        experiments_type_0_item_data
                    )

                    experiments_type_0.append(experiments_type_0_item)

                return experiments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ExperimentDTO] | None, data)

        experiments = _parse_experiments(d.pop("experiments"))

        schema = d.pop("$schema", UNSET)

        experiments_output_body = cls(
            experiments=experiments,
            schema=schema,
        )

        return experiments_output_body
