from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.compare_output_body_deltas import CompareOutputBodyDeltas
    from ..models.compare_row import CompareRow
    from ..models.experiment_dto import ExperimentDTO


T = TypeVar("T", bound="CompareOutputBody")


@_attrs_define
class CompareOutputBody:
    """
    Attributes:
        deltas (CompareOutputBodyDeltas):
        experiments (list[ExperimentDTO] | None):
        rows (list[CompareRow] | None):
        score_names (list[str] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    deltas: CompareOutputBodyDeltas
    experiments: list[ExperimentDTO] | None
    rows: list[CompareRow] | None
    score_names: list[str] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.compare_output_body_deltas import CompareOutputBodyDeltas
        from ..models.compare_row import CompareRow
        from ..models.experiment_dto import ExperimentDTO

        deltas = self.deltas.to_dict()

        experiments: list[dict[str, Any]] | None
        if isinstance(self.experiments, list):
            experiments = []
            for experiments_type_0_item_data in self.experiments:
                experiments_type_0_item = experiments_type_0_item_data.to_dict()
                experiments.append(experiments_type_0_item)

        else:
            experiments = self.experiments

        rows: list[dict[str, Any]] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)

        else:
            rows = self.rows

        score_names: list[str] | None
        if isinstance(self.score_names, list):
            score_names = self.score_names

        else:
            score_names = self.score_names

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deltas": deltas,
                "experiments": experiments,
                "rows": rows,
                "scoreNames": score_names,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.compare_output_body_deltas import CompareOutputBodyDeltas
        from ..models.compare_row import CompareRow
        from ..models.experiment_dto import ExperimentDTO

        d = dict(src_dict)
        deltas = CompareOutputBodyDeltas.from_dict(d.pop("deltas"))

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

        def _parse_rows(data: object) -> list[CompareRow] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = CompareRow.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CompareRow] | None, data)

        rows = _parse_rows(d.pop("rows"))

        def _parse_score_names(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                score_names_type_0 = cast(list[str], data)

                return score_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        score_names = _parse_score_names(d.pop("scoreNames"))

        schema = d.pop("$schema", UNSET)

        compare_output_body = cls(
            deltas=deltas,
            experiments=experiments,
            rows=rows,
            score_names=score_names,
            schema=schema,
        )

        return compare_output_body
