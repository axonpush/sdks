from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.detector_setting import DetectorSetting


T = TypeVar("T", bound="PolicyBody")


@_attrs_define
class PolicyBody:
    """
    Attributes:
        admins_read_pii (bool): Admins read personal data unmasked; the owner always does
        can_read_pii (bool): Whether the caller reads personal data unmasked
        can_set_readers (bool): Whether the caller may change adminsReadPii (the owner only)
        detectors (list[DetectorSetting] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        updated_at (str | Unset):
        updated_by (str | Unset):
    """

    admins_read_pii: bool
    can_read_pii: bool
    can_set_readers: bool
    detectors: list[DetectorSetting] | None
    schema: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    updated_by: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.detector_setting import DetectorSetting

        admins_read_pii = self.admins_read_pii

        can_read_pii = self.can_read_pii

        can_set_readers = self.can_set_readers

        detectors: list[dict[str, Any]] | None
        if isinstance(self.detectors, list):
            detectors = []
            for detectors_type_0_item_data in self.detectors:
                detectors_type_0_item = detectors_type_0_item_data.to_dict()
                detectors.append(detectors_type_0_item)

        else:
            detectors = self.detectors

        schema = self.schema

        updated_at = self.updated_at

        updated_by = self.updated_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "adminsReadPii": admins_read_pii,
                "canReadPii": can_read_pii,
                "canSetReaders": can_set_readers,
                "detectors": detectors,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.detector_setting import DetectorSetting

        d = dict(src_dict)
        admins_read_pii = d.pop("adminsReadPii")

        can_read_pii = d.pop("canReadPii")

        can_set_readers = d.pop("canSetReaders")

        def _parse_detectors(data: object) -> list[DetectorSetting] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                detectors_type_0 = []
                _detectors_type_0 = data
                for detectors_type_0_item_data in _detectors_type_0:
                    detectors_type_0_item = DetectorSetting.from_dict(
                        detectors_type_0_item_data
                    )

                    detectors_type_0.append(detectors_type_0_item)

                return detectors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DetectorSetting] | None, data)

        detectors = _parse_detectors(d.pop("detectors"))

        schema = d.pop("$schema", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        updated_by = d.pop("updatedBy", UNSET)

        policy_body = cls(
            admins_read_pii=admins_read_pii,
            can_read_pii=can_read_pii,
            can_set_readers=can_set_readers,
            detectors=detectors,
            schema=schema,
            updated_at=updated_at,
            updated_by=updated_by,
        )

        return policy_body
