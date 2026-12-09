from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_gates import DatasetExportGates
    from ..models.dataset_export_run_dto import DatasetExportRunDTO
    from ..models.dataset_export_schedule import DatasetExportSchedule
    from ..models.dataset_export_source import DatasetExportSource
    from ..models.dataset_lawful_basis import DatasetLawfulBasis
    from ..models.dataset_licence import DatasetLicence
    from ..models.deid_profile import DeidProfile


T = TypeVar("T", bound="DatasetExportDTO")


@_attrs_define
class DatasetExportDTO:
    """
    Attributes:
        created_at (str):
        deid (DeidProfile):
        description (str):
        destination_ids (list[str] | None):
        format_ (str):
        gates (DatasetExportGates):
        id (str):
        lawful_basis (DatasetLawfulBasis):
        licence (DatasetLicence):
        max_records (int):
        name (str):
        schedule (DatasetExportSchedule):
        source (DatasetExportSource):
        updated_at (str):
        version (int): Latest version number issued
        schema (str | Unset): A URL to the JSON Schema for this object.
        created_by (str | Unset):
        cursor_at (str | Unset): Incremental runs take activity after this time
        last_run (DatasetExportRunDTO | Unset):
        next_run_at (str | Unset):
    """

    created_at: str
    deid: DeidProfile
    description: str
    destination_ids: list[str] | None
    format_: str
    gates: DatasetExportGates
    id: str
    lawful_basis: DatasetLawfulBasis
    licence: DatasetLicence
    max_records: int
    name: str
    schedule: DatasetExportSchedule
    source: DatasetExportSource
    updated_at: str
    version: int
    schema: str | Unset = UNSET
    created_by: str | Unset = UNSET
    cursor_at: str | Unset = UNSET
    last_run: DatasetExportRunDTO | Unset = UNSET
    next_run_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_gates import DatasetExportGates
        from ..models.dataset_export_run_dto import DatasetExportRunDTO
        from ..models.dataset_export_schedule import DatasetExportSchedule
        from ..models.dataset_export_source import DatasetExportSource
        from ..models.dataset_lawful_basis import DatasetLawfulBasis
        from ..models.dataset_licence import DatasetLicence
        from ..models.deid_profile import DeidProfile

        created_at = self.created_at

        deid = self.deid.to_dict()

        description = self.description

        destination_ids: list[str] | None
        if isinstance(self.destination_ids, list):
            destination_ids = self.destination_ids

        else:
            destination_ids = self.destination_ids

        format_ = self.format_

        gates = self.gates.to_dict()

        id = self.id

        lawful_basis = self.lawful_basis.to_dict()

        licence = self.licence.to_dict()

        max_records = self.max_records

        name = self.name

        schedule = self.schedule.to_dict()

        source = self.source.to_dict()

        updated_at = self.updated_at

        version = self.version

        schema = self.schema

        created_by = self.created_by

        cursor_at = self.cursor_at

        last_run: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_run, Unset):
            last_run = self.last_run.to_dict()

        next_run_at = self.next_run_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "deid": deid,
                "description": description,
                "destinationIds": destination_ids,
                "format": format_,
                "gates": gates,
                "id": id,
                "lawfulBasis": lawful_basis,
                "licence": licence,
                "maxRecords": max_records,
                "name": name,
                "schedule": schedule,
                "source": source,
                "updatedAt": updated_at,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if cursor_at is not UNSET:
            field_dict["cursorAt"] = cursor_at
        if last_run is not UNSET:
            field_dict["lastRun"] = last_run
        if next_run_at is not UNSET:
            field_dict["nextRunAt"] = next_run_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_gates import DatasetExportGates
        from ..models.dataset_export_run_dto import DatasetExportRunDTO
        from ..models.dataset_export_schedule import DatasetExportSchedule
        from ..models.dataset_export_source import DatasetExportSource
        from ..models.dataset_lawful_basis import DatasetLawfulBasis
        from ..models.dataset_licence import DatasetLicence
        from ..models.deid_profile import DeidProfile

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        deid = DeidProfile.from_dict(d.pop("deid"))

        description = d.pop("description")

        def _parse_destination_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                destination_ids_type_0 = cast(list[str], data)

                return destination_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        destination_ids = _parse_destination_ids(d.pop("destinationIds"))

        format_ = d.pop("format")

        gates = DatasetExportGates.from_dict(d.pop("gates"))

        id = d.pop("id")

        lawful_basis = DatasetLawfulBasis.from_dict(d.pop("lawfulBasis"))

        licence = DatasetLicence.from_dict(d.pop("licence"))

        max_records = d.pop("maxRecords")

        name = d.pop("name")

        schedule = DatasetExportSchedule.from_dict(d.pop("schedule"))

        source = DatasetExportSource.from_dict(d.pop("source"))

        updated_at = d.pop("updatedAt")

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        created_by = d.pop("createdBy", UNSET)

        cursor_at = d.pop("cursorAt", UNSET)

        _last_run = d.pop("lastRun", UNSET)
        last_run: DatasetExportRunDTO | Unset
        if isinstance(_last_run, Unset):
            last_run = UNSET
        else:
            last_run = DatasetExportRunDTO.from_dict(_last_run)

        next_run_at = d.pop("nextRunAt", UNSET)

        dataset_export_dto = cls(
            created_at=created_at,
            deid=deid,
            description=description,
            destination_ids=destination_ids,
            format_=format_,
            gates=gates,
            id=id,
            lawful_basis=lawful_basis,
            licence=licence,
            max_records=max_records,
            name=name,
            schedule=schedule,
            source=source,
            updated_at=updated_at,
            version=version,
            schema=schema,
            created_by=created_by,
            cursor_at=cursor_at,
            last_run=last_run,
            next_run_at=next_run_at,
        )

        return dataset_export_dto
