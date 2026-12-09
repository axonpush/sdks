from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evaluator_body import EvaluatorBody
    from ..models.test_evaluator_input_body_variables import (
        TestEvaluatorInputBodyVariables,
    )


T = TypeVar("T", bound="TestEvaluatorInputBody")


@_attrs_define
class TestEvaluatorInputBody:
    """
    Attributes:
        evaluator (EvaluatorBody):
        schema (str | Unset): A URL to the JSON Schema for this object.
        session_id (str | Unset):
        span_id (str | Unset):
        trace_id (str | Unset):
        variables (TestEvaluatorInputBodyVariables | Unset):
    """

    evaluator: EvaluatorBody
    schema: str | Unset = UNSET
    session_id: str | Unset = UNSET
    span_id: str | Unset = UNSET
    trace_id: str | Unset = UNSET
    variables: TestEvaluatorInputBodyVariables | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.evaluator_body import EvaluatorBody
        from ..models.test_evaluator_input_body_variables import (
            TestEvaluatorInputBodyVariables,
        )

        evaluator = self.evaluator.to_dict()

        schema = self.schema

        session_id = self.session_id

        span_id = self.span_id

        trace_id = self.trace_id

        variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "evaluator": evaluator,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evaluator_body import EvaluatorBody
        from ..models.test_evaluator_input_body_variables import (
            TestEvaluatorInputBodyVariables,
        )

        d = dict(src_dict)
        evaluator = EvaluatorBody.from_dict(d.pop("evaluator"))

        schema = d.pop("$schema", UNSET)

        session_id = d.pop("sessionId", UNSET)

        span_id = d.pop("spanId", UNSET)

        trace_id = d.pop("traceId", UNSET)

        _variables = d.pop("variables", UNSET)
        variables: TestEvaluatorInputBodyVariables | Unset
        if isinstance(_variables, Unset):
            variables = UNSET
        else:
            variables = TestEvaluatorInputBodyVariables.from_dict(_variables)

        test_evaluator_input_body = cls(
            evaluator=evaluator,
            schema=schema,
            session_id=session_id,
            span_id=span_id,
            trace_id=trace_id,
            variables=variables,
        )

        return test_evaluator_input_body
