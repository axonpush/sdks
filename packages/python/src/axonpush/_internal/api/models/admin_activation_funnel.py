from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdminActivationFunnel")


@_attrs_define
class AdminActivationFunnel:
    """
    Attributes:
        first_dataset_export (int): Of those, how many completed a dataset export run
        first_paid (int): Of those, how many started a paid subscription
        first_trace (int): Of those, how many have received a trace
        signed_up (int): Organisations created in the window
    """

    first_dataset_export: int
    first_paid: int
    first_trace: int
    signed_up: int

    def to_dict(self) -> dict[str, Any]:
        first_dataset_export = self.first_dataset_export

        first_paid = self.first_paid

        first_trace = self.first_trace

        signed_up = self.signed_up

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "firstDatasetExport": first_dataset_export,
                "firstPaid": first_paid,
                "firstTrace": first_trace,
                "signedUp": signed_up,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        first_dataset_export = d.pop("firstDatasetExport")

        first_paid = d.pop("firstPaid")

        first_trace = d.pop("firstTrace")

        signed_up = d.pop("signedUp")

        admin_activation_funnel = cls(
            first_dataset_export=first_dataset_export,
            first_paid=first_paid,
            first_trace=first_trace,
            signed_up=signed_up,
        )

        return admin_activation_funnel
