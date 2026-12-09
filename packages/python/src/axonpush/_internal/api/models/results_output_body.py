from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.experiment_result_dto import ExperimentResultDTO


T = TypeVar("T", bound="ResultsOutputBody")


@_attrs_define
class ResultsOutputBody:
    """
    Attributes:
        results (list[ExperimentResultDTO] | None):
        total (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    results: list[ExperimentResultDTO] | None
    total: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.experiment_result_dto import ExperimentResultDTO

        results: list[dict[str, Any]] | None
        if isinstance(self.results, list):
            results = []
            for results_type_0_item_data in self.results:
                results_type_0_item = results_type_0_item_data.to_dict()
                results.append(results_type_0_item)

        else:
            results = self.results

        total = self.total

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "results": results,
                "total": total,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experiment_result_dto import ExperimentResultDTO

        d = dict(src_dict)

        def _parse_results(data: object) -> list[ExperimentResultDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                results_type_0 = []
                _results_type_0 = data
                for results_type_0_item_data in _results_type_0:
                    results_type_0_item = ExperimentResultDTO.from_dict(
                        results_type_0_item_data
                    )

                    results_type_0.append(results_type_0_item)

                return results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ExperimentResultDTO] | None, data)

        results = _parse_results(d.pop("results"))

        total = d.pop("total")

        schema = d.pop("$schema", UNSET)

        results_output_body = cls(
            results=results,
            total=total,
            schema=schema,
        )

        return results_output_body
