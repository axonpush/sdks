from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.directory_ref import DirectoryRef


T = TypeVar("T", bound="DirectoryResolveInputBody")


@_attrs_define
class DirectoryResolveInputBody:
    """
    Attributes:
        refs (list[DirectoryRef] | None): Records to name, at most 500
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    refs: list[DirectoryRef] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.directory_ref import DirectoryRef

        refs: list[dict[str, Any]] | None
        if isinstance(self.refs, list):
            refs = []
            for refs_type_0_item_data in self.refs:
                refs_type_0_item = refs_type_0_item_data.to_dict()
                refs.append(refs_type_0_item)

        else:
            refs = self.refs

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "refs": refs,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.directory_ref import DirectoryRef

        d = dict(src_dict)

        def _parse_refs(data: object) -> list[DirectoryRef] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                refs_type_0 = []
                _refs_type_0 = data
                for refs_type_0_item_data in _refs_type_0:
                    refs_type_0_item = DirectoryRef.from_dict(refs_type_0_item_data)

                    refs_type_0.append(refs_type_0_item)

                return refs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DirectoryRef] | None, data)

        refs = _parse_refs(d.pop("refs"))

        schema = d.pop("$schema", UNSET)

        directory_resolve_input_body = cls(
            refs=refs,
            schema=schema,
        )

        return directory_resolve_input_body
