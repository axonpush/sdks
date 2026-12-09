from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_lawful_basis_input_basis import (
    DatasetExportLawfulBasisInputBasis,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportLawfulBasisInput")


@_attrs_define
class DatasetExportLawfulBasisInput:
    """
    Attributes:
        basis (DatasetExportLawfulBasisInputBasis):
        confirmed (bool): The caller confirms the statement is true; recorded with who and when
        statement (str): How the basis applies, e.g. where consent was collected
    """

    basis: DatasetExportLawfulBasisInputBasis
    confirmed: bool
    statement: str

    def to_dict(self) -> dict[str, Any]:
        basis = self.basis.value

        confirmed = self.confirmed

        statement = self.statement

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "basis": basis,
                "confirmed": confirmed,
                "statement": statement,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        basis = DatasetExportLawfulBasisInputBasis(d.pop("basis"))

        confirmed = d.pop("confirmed")

        statement = d.pop("statement")

        dataset_export_lawful_basis_input = cls(
            basis=basis,
            confirmed=confirmed,
            statement=statement,
        )

        return dataset_export_lawful_basis_input
