from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.saved_query_dto import SavedQueryDTO


T = TypeVar("T", bound="SavedQueriesOutputBody")


@_attrs_define
class SavedQueriesOutputBody:
    """
    Attributes:
        queries (list[SavedQueryDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    queries: list[SavedQueryDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.saved_query_dto import SavedQueryDTO

        queries: list[dict[str, Any]] | None
        if isinstance(self.queries, list):
            queries = []
            for queries_type_0_item_data in self.queries:
                queries_type_0_item = queries_type_0_item_data.to_dict()
                queries.append(queries_type_0_item)

        else:
            queries = self.queries

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "queries": queries,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.saved_query_dto import SavedQueryDTO

        d = dict(src_dict)

        def _parse_queries(data: object) -> list[SavedQueryDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                queries_type_0 = []
                _queries_type_0 = data
                for queries_type_0_item_data in _queries_type_0:
                    queries_type_0_item = SavedQueryDTO.from_dict(
                        queries_type_0_item_data
                    )

                    queries_type_0.append(queries_type_0_item)

                return queries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SavedQueryDTO] | None, data)

        queries = _parse_queries(d.pop("queries"))

        schema = d.pop("$schema", UNSET)

        saved_queries_output_body = cls(
            queries=queries,
            schema=schema,
        )

        return saved_queries_output_body
