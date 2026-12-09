from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_dto import DatasetExportDTO


T = TypeVar("T", bound="ExportsOutputBody")


@_attrs_define
class ExportsOutputBody:
    """
    Attributes:
        exports (list[DatasetExportDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    exports: list[DatasetExportDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_dto import DatasetExportDTO

        exports: list[dict[str, Any]] | None
        if isinstance(self.exports, list):
            exports = []
            for exports_type_0_item_data in self.exports:
                exports_type_0_item = exports_type_0_item_data.to_dict()
                exports.append(exports_type_0_item)

        else:
            exports = self.exports

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "exports": exports,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_dto import DatasetExportDTO

        d = dict(src_dict)

        def _parse_exports(data: object) -> list[DatasetExportDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exports_type_0 = []
                _exports_type_0 = data
                for exports_type_0_item_data in _exports_type_0:
                    exports_type_0_item = DatasetExportDTO.from_dict(
                        exports_type_0_item_data
                    )

                    exports_type_0.append(exports_type_0_item)

                return exports_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetExportDTO] | None, data)

        exports = _parse_exports(d.pop("exports"))

        schema = d.pop("$schema", UNSET)

        exports_output_body = cls(
            exports=exports,
            schema=schema,
        )

        return exports_output_body
