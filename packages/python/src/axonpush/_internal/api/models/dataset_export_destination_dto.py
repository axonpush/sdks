from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dataset_export_destination_dto_kind import DatasetExportDestinationDTOKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_hugging_face_config import (
        DatasetExportHuggingFaceConfig,
    )
    from ..models.dataset_export_s3_config import DatasetExportS3Config


T = TypeVar("T", bound="DatasetExportDestinationDTO")


@_attrs_define
class DatasetExportDestinationDTO:
    """
    Attributes:
        created_at (str):
        id (str):
        kind (DatasetExportDestinationDTOKind):
        name (str):
        secret_hint (str): Last four characters of the secret key or token
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        hugging_face (DatasetExportHuggingFaceConfig | Unset):
        last_test_error (str | Unset):
        last_test_ok (bool | Unset):
        last_tested_at (str | Unset):
        s3 (DatasetExportS3Config | Unset):
    """

    created_at: str
    id: str
    kind: DatasetExportDestinationDTOKind
    name: str
    secret_hint: str
    updated_at: str
    schema: str | Unset = UNSET
    hugging_face: DatasetExportHuggingFaceConfig | Unset = UNSET
    last_test_error: str | Unset = UNSET
    last_test_ok: bool | Unset = UNSET
    last_tested_at: str | Unset = UNSET
    s3: DatasetExportS3Config | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_hugging_face_config import (
            DatasetExportHuggingFaceConfig,
        )
        from ..models.dataset_export_s3_config import DatasetExportS3Config

        created_at = self.created_at

        id = self.id

        kind = self.kind.value

        name = self.name

        secret_hint = self.secret_hint

        updated_at = self.updated_at

        schema = self.schema

        hugging_face: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hugging_face, Unset):
            hugging_face = self.hugging_face.to_dict()

        last_test_error = self.last_test_error

        last_test_ok = self.last_test_ok

        last_tested_at = self.last_tested_at

        s3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.s3, Unset):
            s3 = self.s3.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "id": id,
                "kind": kind,
                "name": name,
                "secretHint": secret_hint,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if hugging_face is not UNSET:
            field_dict["huggingFace"] = hugging_face
        if last_test_error is not UNSET:
            field_dict["lastTestError"] = last_test_error
        if last_test_ok is not UNSET:
            field_dict["lastTestOk"] = last_test_ok
        if last_tested_at is not UNSET:
            field_dict["lastTestedAt"] = last_tested_at
        if s3 is not UNSET:
            field_dict["s3"] = s3

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_hugging_face_config import (
            DatasetExportHuggingFaceConfig,
        )
        from ..models.dataset_export_s3_config import DatasetExportS3Config

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        id = d.pop("id")

        kind = DatasetExportDestinationDTOKind(d.pop("kind"))

        name = d.pop("name")

        secret_hint = d.pop("secretHint")

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        _hugging_face = d.pop("huggingFace", UNSET)
        hugging_face: DatasetExportHuggingFaceConfig | Unset
        if isinstance(_hugging_face, Unset):
            hugging_face = UNSET
        else:
            hugging_face = DatasetExportHuggingFaceConfig.from_dict(_hugging_face)

        last_test_error = d.pop("lastTestError", UNSET)

        last_test_ok = d.pop("lastTestOk", UNSET)

        last_tested_at = d.pop("lastTestedAt", UNSET)

        _s3 = d.pop("s3", UNSET)
        s3: DatasetExportS3Config | Unset
        if isinstance(_s3, Unset):
            s3 = UNSET
        else:
            s3 = DatasetExportS3Config.from_dict(_s3)

        dataset_export_destination_dto = cls(
            created_at=created_at,
            id=id,
            kind=kind,
            name=name,
            secret_hint=secret_hint,
            updated_at=updated_at,
            schema=schema,
            hugging_face=hugging_face,
            last_test_error=last_test_error,
            last_test_ok=last_test_ok,
            last_tested_at=last_tested_at,
            s3=s3,
        )

        return dataset_export_destination_dto
