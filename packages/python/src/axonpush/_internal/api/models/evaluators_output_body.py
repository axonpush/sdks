from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evaluator_dto import EvaluatorDTO


T = TypeVar("T", bound="EvaluatorsOutputBody")


@_attrs_define
class EvaluatorsOutputBody:
    """
    Attributes:
        evaluators (list[EvaluatorDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    evaluators: list[EvaluatorDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.evaluator_dto import EvaluatorDTO

        evaluators: list[dict[str, Any]] | None
        if isinstance(self.evaluators, list):
            evaluators = []
            for evaluators_type_0_item_data in self.evaluators:
                evaluators_type_0_item = evaluators_type_0_item_data.to_dict()
                evaluators.append(evaluators_type_0_item)

        else:
            evaluators = self.evaluators

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "evaluators": evaluators,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evaluator_dto import EvaluatorDTO

        d = dict(src_dict)

        def _parse_evaluators(data: object) -> list[EvaluatorDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                evaluators_type_0 = []
                _evaluators_type_0 = data
                for evaluators_type_0_item_data in _evaluators_type_0:
                    evaluators_type_0_item = EvaluatorDTO.from_dict(
                        evaluators_type_0_item_data
                    )

                    evaluators_type_0.append(evaluators_type_0_item)

                return evaluators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EvaluatorDTO] | None, data)

        evaluators = _parse_evaluators(d.pop("evaluators"))

        schema = d.pop("$schema", UNSET)

        evaluators_output_body = cls(
            evaluators=evaluators,
            schema=schema,
        )

        return evaluators_output_body
