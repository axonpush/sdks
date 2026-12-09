from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.query_column_dto import QueryColumnDTO


T = TypeVar("T", bound="QueryTableDTO")


@_attrs_define
class QueryTableDTO:
    """
    Attributes:
        columns (list[QueryColumnDTO] | None):
        description (str):
        name (str):
    """

    columns: list[QueryColumnDTO] | None
    description: str
    name: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.query_column_dto import QueryColumnDTO

        columns: list[dict[str, Any]] | None
        if isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

        description = self.description

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "columns": columns,
                "description": description,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.query_column_dto import QueryColumnDTO

        d = dict(src_dict)

        def _parse_columns(data: object) -> list[QueryColumnDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                columns_type_0 = []
                _columns_type_0 = data
                for columns_type_0_item_data in _columns_type_0:
                    columns_type_0_item = QueryColumnDTO.from_dict(
                        columns_type_0_item_data
                    )

                    columns_type_0.append(columns_type_0_item)

                return columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QueryColumnDTO] | None, data)

        columns = _parse_columns(d.pop("columns"))

        description = d.pop("description")

        name = d.pop("name")

        query_table_dto = cls(
            columns=columns,
            description=description,
            name=name,
        )

        return query_table_dto
