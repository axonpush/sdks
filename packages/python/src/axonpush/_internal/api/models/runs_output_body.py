from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evaluator_run_dto import EvaluatorRunDTO


T = TypeVar("T", bound="RunsOutputBody")


@_attrs_define
class RunsOutputBody:
    """
    Attributes:
        runs (list[EvaluatorRunDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    runs: list[EvaluatorRunDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.evaluator_run_dto import EvaluatorRunDTO

        runs: list[dict[str, Any]] | None
        if isinstance(self.runs, list):
            runs = []
            for runs_type_0_item_data in self.runs:
                runs_type_0_item = runs_type_0_item_data.to_dict()
                runs.append(runs_type_0_item)

        else:
            runs = self.runs

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "runs": runs,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evaluator_run_dto import EvaluatorRunDTO

        d = dict(src_dict)

        def _parse_runs(data: object) -> list[EvaluatorRunDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                runs_type_0 = []
                _runs_type_0 = data
                for runs_type_0_item_data in _runs_type_0:
                    runs_type_0_item = EvaluatorRunDTO.from_dict(runs_type_0_item_data)

                    runs_type_0.append(runs_type_0_item)

                return runs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EvaluatorRunDTO] | None, data)

        runs = _parse_runs(d.pop("runs"))

        schema = d.pop("$schema", UNSET)

        runs_output_body = cls(
            runs=runs,
            schema=schema,
        )

        return runs_output_body
