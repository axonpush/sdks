from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewScore")


@_attrs_define
class ReviewScore:
    """
    Attributes:
        config_id (str):
        value (Any): A number, boolean or string fitting the configuration
        comment (str | Unset):
    """

    config_id: str
    value: Any
    comment: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        config_id = self.config_id

        value = self.value

        comment = self.comment

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "configId": config_id,
                "value": value,
            }
        )
        if comment is not UNSET:
            field_dict["comment"] = comment

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        config_id = d.pop("configId")

        value = d.pop("value")

        comment = d.pop("comment", UNSET)

        review_score = cls(
            config_id=config_id,
            value=value,
            comment=comment,
        )

        return review_score
