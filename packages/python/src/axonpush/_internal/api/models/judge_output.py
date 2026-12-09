from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.judge_output_data_type import JudgeOutputDataType
from ..types import UNSET, Unset

T = TypeVar("T", bound="JudgeOutput")


@_attrs_define
class JudgeOutput:
    """
    Attributes:
        data_type (JudgeOutputDataType):
        categories (list[str] | None | Unset):
        max_ (float | Unset):
        min_ (float | Unset):
    """

    data_type: JudgeOutputDataType
    categories: list[str] | None | Unset = UNSET
    max_: float | Unset = UNSET
    min_: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data_type = self.data_type.value

        categories: list[str] | None | Unset
        if isinstance(self.categories, Unset):
            categories = UNSET
        elif isinstance(self.categories, list):
            categories = self.categories

        else:
            categories = self.categories

        max_ = self.max_

        min_ = self.min_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dataType": data_type,
            }
        )
        if categories is not UNSET:
            field_dict["categories"] = categories
        if max_ is not UNSET:
            field_dict["max"] = max_
        if min_ is not UNSET:
            field_dict["min"] = min_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        data_type = JudgeOutputDataType(d.pop("dataType"))

        def _parse_categories(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                categories_type_0 = cast(list[str], data)

                return categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        categories = _parse_categories(d.pop("categories", UNSET))

        max_ = d.pop("max", UNSET)

        min_ = d.pop("min", UNSET)

        judge_output = cls(
            data_type=data_type,
            categories=categories,
            max_=max_,
            min_=min_,
        )

        return judge_output
