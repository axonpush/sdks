from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_export_hugging_face_config import (
        DatasetExportHuggingFaceConfig,
    )
    from ..models.dataset_export_s3_config import DatasetExportS3Config


T = TypeVar("T", bound="UpdateDestinationInputBody")


@_attrs_define
class UpdateDestinationInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        hugging_face (DatasetExportHuggingFaceConfig | Unset):
        name (str | Unset):
        s3 (DatasetExportS3Config | Unset):
        secret (str | Unset):
    """

    schema: str | Unset = UNSET
    hugging_face: DatasetExportHuggingFaceConfig | Unset = UNSET
    name: str | Unset = UNSET
    s3: DatasetExportS3Config | Unset = UNSET
    secret: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_export_hugging_face_config import (
            DatasetExportHuggingFaceConfig,
        )
        from ..models.dataset_export_s3_config import DatasetExportS3Config

        schema = self.schema

        hugging_face: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hugging_face, Unset):
            hugging_face = self.hugging_face.to_dict()

        name = self.name

        s3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.s3, Unset):
            s3 = self.s3.to_dict()

        secret = self.secret

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if hugging_face is not UNSET:
            field_dict["huggingFace"] = hugging_face
        if name is not UNSET:
            field_dict["name"] = name
        if s3 is not UNSET:
            field_dict["s3"] = s3
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_export_hugging_face_config import (
            DatasetExportHuggingFaceConfig,
        )
        from ..models.dataset_export_s3_config import DatasetExportS3Config

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        _hugging_face = d.pop("huggingFace", UNSET)
        hugging_face: DatasetExportHuggingFaceConfig | Unset
        if isinstance(_hugging_face, Unset):
            hugging_face = UNSET
        else:
            hugging_face = DatasetExportHuggingFaceConfig.from_dict(_hugging_face)

        name = d.pop("name", UNSET)

        _s3 = d.pop("s3", UNSET)
        s3: DatasetExportS3Config | Unset
        if isinstance(_s3, Unset):
            s3 = UNSET
        else:
            s3 = DatasetExportS3Config.from_dict(_s3)

        secret = d.pop("secret", UNSET)

        update_destination_input_body = cls(
            schema=schema,
            hugging_face=hugging_face,
            name=name,
            s3=s3,
            secret=secret,
        )

        return update_destination_input_body
