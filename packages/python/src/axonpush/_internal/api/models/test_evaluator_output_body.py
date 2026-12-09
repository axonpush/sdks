from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evaluation_result import EvaluationResult
    from ..models.test_evaluator_output_body_fields import TestEvaluatorOutputBodyFields


T = TypeVar("T", bound="TestEvaluatorOutputBody")


@_attrs_define
class TestEvaluatorOutputBody:
    """
    Attributes:
        fields (TestEvaluatorOutputBodyFields):
        result (EvaluationResult):
        schema (str | Unset): A URL to the JSON Schema for this object.
        error (str | Unset):
    """

    fields: TestEvaluatorOutputBodyFields
    result: EvaluationResult
    schema: str | Unset = UNSET
    error: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.evaluation_result import EvaluationResult
        from ..models.test_evaluator_output_body_fields import (
            TestEvaluatorOutputBodyFields,
        )

        fields = self.fields.to_dict()

        result = self.result.to_dict()

        schema = self.schema

        error = self.error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "fields": fields,
                "result": result,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evaluation_result import EvaluationResult
        from ..models.test_evaluator_output_body_fields import (
            TestEvaluatorOutputBodyFields,
        )

        d = dict(src_dict)
        fields = TestEvaluatorOutputBodyFields.from_dict(d.pop("fields"))

        result = EvaluationResult.from_dict(d.pop("result"))

        schema = d.pop("$schema", UNSET)

        error = d.pop("error", UNSET)

        test_evaluator_output_body = cls(
            fields=fields,
            result=result,
            schema=schema,
            error=error,
        )

        return test_evaluator_output_body
