from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_body_format import DatasetExportBodyFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_gates import DatasetExportGates
    from ..models.dataset_export_lawful_basis_input import DatasetExportLawfulBasisInput
    from ..models.dataset_export_licence_input import DatasetExportLicenceInput
    from ..models.dataset_export_schedule import DatasetExportSchedule
    from ..models.dataset_export_source import DatasetExportSource
    from ..models.deid_profile import DeidProfile


T = TypeVar("T", bound="DatasetExportBody")


@_attrs_define
class DatasetExportBody:
    """
    Attributes:
        deid (DeidProfile):
        format_ (DatasetExportBodyFormat):
        gates (DatasetExportGates):
        lawful_basis (DatasetExportLawfulBasisInput):
        licence (DatasetExportLicenceInput):
        name (str):
        schedule (DatasetExportSchedule):
        source (DatasetExportSource):
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        destination_ids (list[str] | None | Unset):
        max_records (int | Unset): Stop after this many records; default 100000
    """

    deid: DeidProfile
    format_: DatasetExportBodyFormat
    gates: DatasetExportGates
    lawful_basis: DatasetExportLawfulBasisInput
    licence: DatasetExportLicenceInput
    name: str
    schedule: DatasetExportSchedule
    source: DatasetExportSource
    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    destination_ids: list[str] | None | Unset = UNSET
    max_records: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_gates import DatasetExportGates
        from ..models.dataset_export_lawful_basis_input import (
            DatasetExportLawfulBasisInput,
        )
        from ..models.dataset_export_licence_input import DatasetExportLicenceInput
        from ..models.dataset_export_schedule import DatasetExportSchedule
        from ..models.dataset_export_source import DatasetExportSource
        from ..models.deid_profile import DeidProfile

        deid = self.deid.to_dict()

        format_ = self.format_.value

        gates = self.gates.to_dict()

        lawful_basis = self.lawful_basis.to_dict()

        licence = self.licence.to_dict()

        name = self.name

        schedule = self.schedule.to_dict()

        source = self.source.to_dict()

        schema = self.schema

        description = self.description

        destination_ids: list[str] | None | Unset
        if isinstance(self.destination_ids, Unset):
            destination_ids = UNSET
        elif isinstance(self.destination_ids, list):
            destination_ids = self.destination_ids

        else:
            destination_ids = self.destination_ids

        max_records = self.max_records

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deid": deid,
                "format": format_,
                "gates": gates,
                "lawfulBasis": lawful_basis,
                "licence": licence,
                "name": name,
                "schedule": schedule,
                "source": source,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if destination_ids is not UNSET:
            field_dict["destinationIds"] = destination_ids
        if max_records is not UNSET:
            field_dict["maxRecords"] = max_records

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_gates import DatasetExportGates
        from ..models.dataset_export_lawful_basis_input import (
            DatasetExportLawfulBasisInput,
        )
        from ..models.dataset_export_licence_input import DatasetExportLicenceInput
        from ..models.dataset_export_schedule import DatasetExportSchedule
        from ..models.dataset_export_source import DatasetExportSource
        from ..models.deid_profile import DeidProfile

        d = dict(src_dict)
        deid = DeidProfile.from_dict(d.pop("deid"))

        format_ = DatasetExportBodyFormat(d.pop("format"))

        gates = DatasetExportGates.from_dict(d.pop("gates"))

        lawful_basis = DatasetExportLawfulBasisInput.from_dict(d.pop("lawfulBasis"))

        licence = DatasetExportLicenceInput.from_dict(d.pop("licence"))

        name = d.pop("name")

        schedule = DatasetExportSchedule.from_dict(d.pop("schedule"))

        source = DatasetExportSource.from_dict(d.pop("source"))

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        def _parse_destination_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                destination_ids_type_0 = cast(list[str], data)

                return destination_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        destination_ids = _parse_destination_ids(d.pop("destinationIds", UNSET))

        max_records = d.pop("maxRecords", UNSET)

        dataset_export_body = cls(
            deid=deid,
            format_=format_,
            gates=gates,
            lawful_basis=lawful_basis,
            licence=licence,
            name=name,
            schedule=schedule,
            source=source,
            schema=schema,
            description=description,
            destination_ids=destination_ids,
            max_records=max_records,
        )

        return dataset_export_body
