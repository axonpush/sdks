from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.refusal_reason_dto import RefusalReasonDTO


T = TypeVar("T", bound="RefusalsOutputBody")


@_attrs_define
class RefusalsOutputBody:
    """
    Attributes:
        http_refusals (int): HTTP requests answered 401, 403 or 429 in the same window, which total leaves out
        note (str): What total leaves out
        reasons (list[RefusalReasonDTO] | None):
        total (int): Refusals by agents, models and tools; refused HTTP requests are counted apart
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    http_refusals: int
    note: str
    reasons: list[RefusalReasonDTO] | None
    total: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.refusal_reason_dto import RefusalReasonDTO

        http_refusals = self.http_refusals

        note = self.note

        reasons: list[dict[str, Any]] | None
        if isinstance(self.reasons, list):
            reasons = []
            for reasons_type_0_item_data in self.reasons:
                reasons_type_0_item = reasons_type_0_item_data.to_dict()
                reasons.append(reasons_type_0_item)

        else:
            reasons = self.reasons

        total = self.total

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "httpRefusals": http_refusals,
                "note": note,
                "reasons": reasons,
                "total": total,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.refusal_reason_dto import RefusalReasonDTO

        d = dict(src_dict)
        http_refusals = d.pop("httpRefusals")

        note = d.pop("note")

        def _parse_reasons(data: object) -> list[RefusalReasonDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reasons_type_0 = []
                _reasons_type_0 = data
                for reasons_type_0_item_data in _reasons_type_0:
                    reasons_type_0_item = RefusalReasonDTO.from_dict(
                        reasons_type_0_item_data
                    )

                    reasons_type_0.append(reasons_type_0_item)

                return reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RefusalReasonDTO] | None, data)

        reasons = _parse_reasons(d.pop("reasons"))

        total = d.pop("total")

        schema = d.pop("$schema", UNSET)

        refusals_output_body = cls(
            http_refusals=http_refusals,
            note=note,
            reasons=reasons,
            total=total,
            schema=schema,
        )

        return refusals_output_body
