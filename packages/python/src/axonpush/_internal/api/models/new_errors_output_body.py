from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.new_error_dto import NewErrorDTO


T = TypeVar("T", bound="NewErrorsOutputBody")


@_attrs_define
class NewErrorsOutputBody:
    """
    Attributes:
        errors (list[NewErrorDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    errors: list[NewErrorDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.new_error_dto import NewErrorDTO

        errors: list[dict[str, Any]] | None
        if isinstance(self.errors, list):
            errors = []
            for errors_type_0_item_data in self.errors:
                errors_type_0_item = errors_type_0_item_data.to_dict()
                errors.append(errors_type_0_item)

        else:
            errors = self.errors

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "errors": errors,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.new_error_dto import NewErrorDTO

        d = dict(src_dict)

        def _parse_errors(data: object) -> list[NewErrorDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                errors_type_0 = []
                _errors_type_0 = data
                for errors_type_0_item_data in _errors_type_0:
                    errors_type_0_item = NewErrorDTO.from_dict(errors_type_0_item_data)

                    errors_type_0.append(errors_type_0_item)

                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NewErrorDTO] | None, data)

        errors = _parse_errors(d.pop("errors"))

        schema = d.pop("$schema", UNSET)

        new_errors_output_body = cls(
            errors=errors,
            schema=schema,
        )

        return new_errors_output_body
