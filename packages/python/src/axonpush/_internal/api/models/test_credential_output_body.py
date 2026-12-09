from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TestCredentialOutputBody")


@_attrs_define
class TestCredentialOutputBody:
    """
    Attributes:
        latency_ms (float):
        model (str):
        ok (bool):
        schema (str | Unset): A URL to the JSON Schema for this object.
        error (str | Unset):
    """

    latency_ms: float
    model: str
    ok: bool
    schema: str | Unset = UNSET
    error: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        latency_ms = self.latency_ms

        model = self.model

        ok = self.ok

        schema = self.schema

        error = self.error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "latencyMs": latency_ms,
                "model": model,
                "ok": ok,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        latency_ms = d.pop("latencyMs")

        model = d.pop("model")

        ok = d.pop("ok")

        schema = d.pop("$schema", UNSET)

        error = d.pop("error", UNSET)

        test_credential_output_body = cls(
            latency_ms=latency_ms,
            model=model,
            ok=ok,
            schema=schema,
            error=error,
        )

        return test_credential_output_body
