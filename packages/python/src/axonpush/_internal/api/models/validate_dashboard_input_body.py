from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_spec import DashboardSpec


T = TypeVar("T", bound="ValidateDashboardInputBody")


@_attrs_define
class ValidateDashboardInputBody:
    """
    Attributes:
        spec (DashboardSpec):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    spec: DashboardSpec
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dashboard_spec import DashboardSpec

        spec = self.spec.to_dict()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spec": spec,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_spec import DashboardSpec

        d = dict(src_dict)
        spec = DashboardSpec.from_dict(d.pop("spec"))

        schema = d.pop("$schema", UNSET)

        validate_dashboard_input_body = cls(
            spec=spec,
            schema=schema,
        )

        return validate_dashboard_input_body
