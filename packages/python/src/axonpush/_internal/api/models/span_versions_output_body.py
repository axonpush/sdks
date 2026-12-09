from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.span_version_dto import SpanVersionDTO


T = TypeVar("T", bound="SpanVersionsOutputBody")


@_attrs_define
class SpanVersionsOutputBody:
    """
    Attributes:
        span_id (str):
        trace_id (str):
        truncated (bool): true when more than 50 versions exist; the oldest 50 are returned
        versions (list[SpanVersionDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    span_id: str
    trace_id: str
    truncated: bool
    versions: list[SpanVersionDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.span_version_dto import SpanVersionDTO

        span_id = self.span_id

        trace_id = self.trace_id

        truncated = self.truncated

        versions: list[dict[str, Any]] | None
        if isinstance(self.versions, list):
            versions = []
            for versions_type_0_item_data in self.versions:
                versions_type_0_item = versions_type_0_item_data.to_dict()
                versions.append(versions_type_0_item)

        else:
            versions = self.versions

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spanId": span_id,
                "traceId": trace_id,
                "truncated": truncated,
                "versions": versions,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.span_version_dto import SpanVersionDTO

        d = dict(src_dict)
        span_id = d.pop("spanId")

        trace_id = d.pop("traceId")

        truncated = d.pop("truncated")

        def _parse_versions(data: object) -> list[SpanVersionDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                versions_type_0 = []
                _versions_type_0 = data
                for versions_type_0_item_data in _versions_type_0:
                    versions_type_0_item = SpanVersionDTO.from_dict(
                        versions_type_0_item_data
                    )

                    versions_type_0.append(versions_type_0_item)

                return versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpanVersionDTO] | None, data)

        versions = _parse_versions(d.pop("versions"))

        schema = d.pop("$schema", UNSET)

        span_versions_output_body = cls(
            span_id=span_id,
            trace_id=trace_id,
            truncated=truncated,
            versions=versions,
            schema=schema,
        )

        return span_versions_output_body
