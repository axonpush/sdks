from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_destination_input_body_kind import CreateDestinationInputBodyKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_hugging_face_config import (
        DatasetExportHuggingFaceConfig,
    )
    from ..models.dataset_export_s3_config import DatasetExportS3Config


T = TypeVar("T", bound="CreateDestinationInputBody")


@_attrs_define
class CreateDestinationInputBody:
    """
    Attributes:
        kind (CreateDestinationInputBodyKind):
        name (str):
        secret (str): The S3 secret access key or the Hugging Face token; stored encrypted and never returned
        schema (str | Unset): A URL to the JSON Schema for this object.
        hugging_face (DatasetExportHuggingFaceConfig | Unset):
        s3 (DatasetExportS3Config | Unset):
    """

    kind: CreateDestinationInputBodyKind
    name: str
    secret: str
    schema: str | Unset = UNSET
    hugging_face: DatasetExportHuggingFaceConfig | Unset = UNSET
    s3: DatasetExportS3Config | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_hugging_face_config import (
            DatasetExportHuggingFaceConfig,
        )
        from ..models.dataset_export_s3_config import DatasetExportS3Config

        kind = self.kind.value

        name = self.name

        secret = self.secret

        schema = self.schema

        hugging_face: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hugging_face, Unset):
            hugging_face = self.hugging_face.to_dict()

        s3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.s3, Unset):
            s3 = self.s3.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "name": name,
                "secret": secret,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if hugging_face is not UNSET:
            field_dict["huggingFace"] = hugging_face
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
        kind = CreateDestinationInputBodyKind(d.pop("kind"))

        name = d.pop("name")

        secret = d.pop("secret")

        schema = d.pop("$schema", UNSET)

        _hugging_face = d.pop("huggingFace", UNSET)
        hugging_face: DatasetExportHuggingFaceConfig | Unset
        if isinstance(_hugging_face, Unset):
            hugging_face = UNSET
        else:
            hugging_face = DatasetExportHuggingFaceConfig.from_dict(_hugging_face)

        _s3 = d.pop("s3", UNSET)
        s3: DatasetExportS3Config | Unset
        if isinstance(_s3, Unset):
            s3 = UNSET
        else:
            s3 = DatasetExportS3Config.from_dict(_s3)

        create_destination_input_body = cls(
            kind=kind,
            name=name,
            secret=secret,
            schema=schema,
            hugging_face=hugging_face,
            s3=s3,
        )

        return create_destination_input_body
