from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.import_input_body_format import ImportInputBodyFormat
from ..types import UNSET, Unset

T = TypeVar("T", bound="ImportInputBody")


@_attrs_define
class ImportInputBody:
    """
    Attributes:
        content (str):
        format_ (ImportInputBodyFormat):
        schema (str | Unset): A URL to the JSON Schema for this object.
        expected_column (str | Unset): Column or key holding the expected output; default expected_output, then expected
        input_column (str | Unset): Column or key holding the input; default input. Empty with columns set takes the
            whole row.
        metadata_columns (list[str] | None | Unset):
        note (str | Unset):
    """

    content: str
    format_: ImportInputBodyFormat
    schema: str | Unset = UNSET
    expected_column: str | Unset = UNSET
    input_column: str | Unset = UNSET
    metadata_columns: list[str] | None | Unset = UNSET
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        format_ = self.format_.value

        schema = self.schema

        expected_column = self.expected_column

        input_column = self.input_column

        metadata_columns: list[str] | None | Unset
        if isinstance(self.metadata_columns, Unset):
            metadata_columns = UNSET
        elif isinstance(self.metadata_columns, list):
            metadata_columns = self.metadata_columns

        else:
            metadata_columns = self.metadata_columns

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
                "format": format_,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if expected_column is not UNSET:
            field_dict["expectedColumn"] = expected_column
        if input_column is not UNSET:
            field_dict["inputColumn"] = input_column
        if metadata_columns is not UNSET:
            field_dict["metadataColumns"] = metadata_columns
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content = d.pop("content")

        format_ = ImportInputBodyFormat(d.pop("format"))

        schema = d.pop("$schema", UNSET)

        expected_column = d.pop("expectedColumn", UNSET)

        input_column = d.pop("inputColumn", UNSET)

        def _parse_metadata_columns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                metadata_columns_type_0 = cast(list[str], data)

                return metadata_columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        metadata_columns = _parse_metadata_columns(d.pop("metadataColumns", UNSET))

        note = d.pop("note", UNSET)

        import_input_body = cls(
            content=content,
            format_=format_,
            schema=schema,
            expected_column=expected_column,
            input_column=input_column,
            metadata_columns=metadata_columns,
            note=note,
        )

        return import_input_body
