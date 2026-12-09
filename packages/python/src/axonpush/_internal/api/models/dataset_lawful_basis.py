from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetLawfulBasis")


@_attrs_define
class DatasetLawfulBasis:
    """
    Attributes:
        basis (str):
        confirmed_at (str):
        confirmed_by (str):
        statement (str):
    """

    basis: str
    confirmed_at: str
    confirmed_by: str
    statement: str

    def to_dict(self) -> dict[str, Any]:
        basis = self.basis

        confirmed_at = self.confirmed_at

        confirmed_by = self.confirmed_by

        statement = self.statement

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "basis": basis,
                "confirmedAt": confirmed_at,
                "confirmedBy": confirmed_by,
                "statement": statement,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        basis = d.pop("basis")

        confirmed_at = d.pop("confirmedAt")

        confirmed_by = d.pop("confirmedBy")

        statement = d.pop("statement")

        dataset_lawful_basis = cls(
            basis=basis,
            confirmed_at=confirmed_at,
            confirmed_by=confirmed_by,
            statement=statement,
        )

        return dataset_lawful_basis
