from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.compare_row_results import CompareRowResults


T = TypeVar("T", bound="CompareRow")


@_attrs_define
class CompareRow:
    """
    Attributes:
        item_id (str):
        results (CompareRowResults):
        expected_output (Any | Unset):
        input_ (Any | Unset):
    """

    item_id: str
    results: CompareRowResults
    expected_output: Any | Unset = UNSET
    input_: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.compare_row_results import CompareRowResults

        item_id = self.item_id

        results = self.results.to_dict()

        expected_output = self.expected_output

        input_ = self.input_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "itemId": item_id,
                "results": results,
            }
        )
        if expected_output is not UNSET:
            field_dict["expectedOutput"] = expected_output
        if input_ is not UNSET:
            field_dict["input"] = input_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.compare_row_results import CompareRowResults

        d = dict(src_dict)
        item_id = d.pop("itemId")

        results = CompareRowResults.from_dict(d.pop("results"))

        expected_output = d.pop("expectedOutput", UNSET)

        input_ = d.pop("input", UNSET)

        compare_row = cls(
            item_id=item_id,
            results=results,
            expected_output=expected_output,
            input_=input_,
        )

        return compare_row
