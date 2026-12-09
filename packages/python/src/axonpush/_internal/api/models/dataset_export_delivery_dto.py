from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_delivery_dto_status import DatasetExportDeliveryDTOStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportDeliveryDTO")


@_attrs_define
class DatasetExportDeliveryDTO:
    """
    Attributes:
        attempts (int):
        created_at (str):
        destination_id (str):
        destination_name (str):
        id (str):
        kind (str):
        status (DatasetExportDeliveryDTOStatus):
        error (str | Unset):
        finished_at (str | Unset):
        location (str | Unset):
        next_attempt_at (str | Unset):
    """

    attempts: int
    created_at: str
    destination_id: str
    destination_name: str
    id: str
    kind: str
    status: DatasetExportDeliveryDTOStatus
    error: str | Unset = UNSET
    finished_at: str | Unset = UNSET
    location: str | Unset = UNSET
    next_attempt_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        attempts = self.attempts

        created_at = self.created_at

        destination_id = self.destination_id

        destination_name = self.destination_name

        id = self.id

        kind = self.kind

        status = self.status.value

        error = self.error

        finished_at = self.finished_at

        location = self.location

        next_attempt_at = self.next_attempt_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "attempts": attempts,
                "createdAt": created_at,
                "destinationId": destination_id,
                "destinationName": destination_name,
                "id": id,
                "kind": kind,
                "status": status,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if location is not UNSET:
            field_dict["location"] = location
        if next_attempt_at is not UNSET:
            field_dict["nextAttemptAt"] = next_attempt_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attempts = d.pop("attempts")

        created_at = d.pop("createdAt")

        destination_id = d.pop("destinationId")

        destination_name = d.pop("destinationName")

        id = d.pop("id")

        kind = d.pop("kind")

        status = DatasetExportDeliveryDTOStatus(d.pop("status"))

        error = d.pop("error", UNSET)

        finished_at = d.pop("finishedAt", UNSET)

        location = d.pop("location", UNSET)

        next_attempt_at = d.pop("nextAttemptAt", UNSET)

        dataset_export_delivery_dto = cls(
            attempts=attempts,
            created_at=created_at,
            destination_id=destination_id,
            destination_name=destination_name,
            id=id,
            kind=kind,
            status=status,
            error=error,
            finished_at=finished_at,
            location=location,
            next_attempt_at=next_attempt_at,
        )

        return dataset_export_delivery_dto
