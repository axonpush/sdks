from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportDestinationTest")


@_attrs_define
class DatasetExportDestinationTest:
    """
    Attributes:
        latency_ms (float):
        message (str):
        ok (bool):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    latency_ms: float
    message: str
    ok: bool
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        latency_ms = self.latency_ms

        message = self.message

        ok = self.ok

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "latencyMs": latency_ms,
                "message": message,
                "ok": ok,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        latency_ms = d.pop("latencyMs")

        message = d.pop("message")

        ok = d.pop("ok")

        schema = d.pop("$schema", UNSET)

        dataset_export_destination_test = cls(
            latency_ms=latency_ms,
            message=message,
            ok=ok,
            schema=schema,
        )

        return dataset_export_destination_test
