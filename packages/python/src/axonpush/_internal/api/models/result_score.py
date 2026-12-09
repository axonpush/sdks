from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResultScore")


@_attrs_define
class ResultScore:
    """
    Attributes:
        evaluator_id (str):
        name (str):
        comment (str | Unset):
        label (str | Unset):
        value (float | Unset):
    """

    evaluator_id: str
    name: str
    comment: str | Unset = UNSET
    label: str | Unset = UNSET
    value: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        evaluator_id = self.evaluator_id

        name = self.name

        comment = self.comment

        label = self.label

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "evaluatorId": evaluator_id,
                "name": name,
            }
        )
        if comment is not UNSET:
            field_dict["comment"] = comment
        if label is not UNSET:
            field_dict["label"] = label
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        evaluator_id = d.pop("evaluatorId")

        name = d.pop("name")

        comment = d.pop("comment", UNSET)

        label = d.pop("label", UNSET)

        value = d.pop("value", UNSET)

        result_score = cls(
            evaluator_id=evaluator_id,
            name=name,
            comment=comment,
            label=label,
            value=value,
        )

        return result_score
