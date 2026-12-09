from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.query_example_dto import QueryExampleDTO
    from ..models.query_function_dto import QueryFunctionDTO
    from ..models.query_table_dto import QueryTableDTO


T = TypeVar("T", bound="QuerySchemaOutputBody")


@_attrs_define
class QuerySchemaOutputBody:
    """
    Attributes:
        examples (list[QueryExampleDTO] | None):
        functions (list[QueryFunctionDTO] | None):
        notes (list[str] | None):
        tables (list[QueryTableDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    examples: list[QueryExampleDTO] | None
    functions: list[QueryFunctionDTO] | None
    notes: list[str] | None
    tables: list[QueryTableDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.query_example_dto import QueryExampleDTO
        from ..models.query_function_dto import QueryFunctionDTO
        from ..models.query_table_dto import QueryTableDTO

        examples: list[dict[str, Any]] | None
        if isinstance(self.examples, list):
            examples = []
            for examples_type_0_item_data in self.examples:
                examples_type_0_item = examples_type_0_item_data.to_dict()
                examples.append(examples_type_0_item)

        else:
            examples = self.examples

        functions: list[dict[str, Any]] | None
        if isinstance(self.functions, list):
            functions = []
            for functions_type_0_item_data in self.functions:
                functions_type_0_item = functions_type_0_item_data.to_dict()
                functions.append(functions_type_0_item)

        else:
            functions = self.functions

        notes: list[str] | None
        if isinstance(self.notes, list):
            notes = self.notes

        else:
            notes = self.notes

        tables: list[dict[str, Any]] | None
        if isinstance(self.tables, list):
            tables = []
            for tables_type_0_item_data in self.tables:
                tables_type_0_item = tables_type_0_item_data.to_dict()
                tables.append(tables_type_0_item)

        else:
            tables = self.tables

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "examples": examples,
                "functions": functions,
                "notes": notes,
                "tables": tables,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.query_example_dto import QueryExampleDTO
        from ..models.query_function_dto import QueryFunctionDTO
        from ..models.query_table_dto import QueryTableDTO

        d = dict(src_dict)

        def _parse_examples(data: object) -> list[QueryExampleDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                examples_type_0 = []
                _examples_type_0 = data
                for examples_type_0_item_data in _examples_type_0:
                    examples_type_0_item = QueryExampleDTO.from_dict(
                        examples_type_0_item_data
                    )

                    examples_type_0.append(examples_type_0_item)

                return examples_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QueryExampleDTO] | None, data)

        examples = _parse_examples(d.pop("examples"))

        def _parse_functions(data: object) -> list[QueryFunctionDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                functions_type_0 = []
                _functions_type_0 = data
                for functions_type_0_item_data in _functions_type_0:
                    functions_type_0_item = QueryFunctionDTO.from_dict(
                        functions_type_0_item_data
                    )

                    functions_type_0.append(functions_type_0_item)

                return functions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QueryFunctionDTO] | None, data)

        functions = _parse_functions(d.pop("functions"))

        def _parse_notes(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notes_type_0 = cast(list[str], data)

                return notes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        notes = _parse_notes(d.pop("notes"))

        def _parse_tables(data: object) -> list[QueryTableDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tables_type_0 = []
                _tables_type_0 = data
                for tables_type_0_item_data in _tables_type_0:
                    tables_type_0_item = QueryTableDTO.from_dict(
                        tables_type_0_item_data
                    )

                    tables_type_0.append(tables_type_0_item)

                return tables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QueryTableDTO] | None, data)

        tables = _parse_tables(d.pop("tables"))

        schema = d.pop("$schema", UNSET)

        query_schema_output_body = cls(
            examples=examples,
            functions=functions,
            notes=notes,
            tables=tables,
            schema=schema,
        )

        return query_schema_output_body
