from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_input_body_detectors import UpdateInputBodyDetectors


T = TypeVar("T", bound="UpdateInputBody")


@_attrs_define
class UpdateInputBody:
    """
    Attributes:
        admins_read_pii (bool):
        detectors (UpdateInputBodyDetectors): Action per detector; detectors left out are kept
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    admins_read_pii: bool
    detectors: UpdateInputBodyDetectors
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_input_body_detectors import UpdateInputBodyDetectors

        admins_read_pii = self.admins_read_pii

        detectors = self.detectors.to_dict()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "adminsReadPii": admins_read_pii,
                "detectors": detectors,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_input_body_detectors import UpdateInputBodyDetectors

        d = dict(src_dict)
        admins_read_pii = d.pop("adminsReadPii")

        detectors = UpdateInputBodyDetectors.from_dict(d.pop("detectors"))

        schema = d.pop("$schema", UNSET)

        update_input_body = cls(
            admins_read_pii=admins_read_pii,
            detectors=detectors,
            schema=schema,
        )

        return update_input_body
