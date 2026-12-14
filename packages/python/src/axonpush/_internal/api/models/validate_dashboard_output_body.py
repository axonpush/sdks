from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.spec_problem import SpecProblem


T = TypeVar("T", bound="ValidateDashboardOutputBody")


@_attrs_define
class ValidateDashboardOutputBody:
    """
    Attributes:
        errors (list[SpecProblem] | None):
        ok (bool):
        warnings (list[SpecProblem] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    errors: list[SpecProblem] | None
    ok: bool
    warnings: list[SpecProblem] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.spec_problem import SpecProblem

        errors: list[dict[str, Any]] | None
        if isinstance(self.errors, list):
            errors = []
            for errors_type_0_item_data in self.errors:
                errors_type_0_item = errors_type_0_item_data.to_dict()
                errors.append(errors_type_0_item)

        else:
            errors = self.errors

        ok = self.ok

        warnings: list[dict[str, Any]] | None
        if isinstance(self.warnings, list):
            warnings = []
            for warnings_type_0_item_data in self.warnings:
                warnings_type_0_item = warnings_type_0_item_data.to_dict()
                warnings.append(warnings_type_0_item)

        else:
            warnings = self.warnings

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "errors": errors,
                "ok": ok,
                "warnings": warnings,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.spec_problem import SpecProblem

        d = dict(src_dict)

        def _parse_errors(data: object) -> list[SpecProblem] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                errors_type_0 = []
                _errors_type_0 = data
                for errors_type_0_item_data in _errors_type_0:
                    errors_type_0_item = SpecProblem.from_dict(errors_type_0_item_data)

                    errors_type_0.append(errors_type_0_item)

                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpecProblem] | None, data)

        errors = _parse_errors(d.pop("errors"))

        ok = d.pop("ok")

        def _parse_warnings(data: object) -> list[SpecProblem] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = []
                _warnings_type_0 = data
                for warnings_type_0_item_data in _warnings_type_0:
                    warnings_type_0_item = SpecProblem.from_dict(
                        warnings_type_0_item_data
                    )

                    warnings_type_0.append(warnings_type_0_item)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpecProblem] | None, data)

        warnings = _parse_warnings(d.pop("warnings"))

        schema = d.pop("$schema", UNSET)

        validate_dashboard_output_body = cls(
            errors=errors,
            ok=ok,
            warnings=warnings,
            schema=schema,
        )

        return validate_dashboard_output_body
