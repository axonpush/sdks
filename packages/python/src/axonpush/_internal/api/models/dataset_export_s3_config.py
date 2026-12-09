from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportS3Config")


@_attrs_define
class DatasetExportS3Config:
    """
    Attributes:
        access_key_id (str):
        bucket (str):
        endpoint (str | Unset): For S3-compatible stores (R2, MinIO, RustFS); empty means AWS
        force_path_style (bool | Unset):
        prefix (str | Unset):
        region (str | Unset): Defaults to us-east-1
    """

    access_key_id: str
    bucket: str
    endpoint: str | Unset = UNSET
    force_path_style: bool | Unset = UNSET
    prefix: str | Unset = UNSET
    region: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        access_key_id = self.access_key_id

        bucket = self.bucket

        endpoint = self.endpoint

        force_path_style = self.force_path_style

        prefix = self.prefix

        region = self.region

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "accessKeyId": access_key_id,
                "bucket": bucket,
            }
        )
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if force_path_style is not UNSET:
            field_dict["forcePathStyle"] = force_path_style
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access_key_id = d.pop("accessKeyId")

        bucket = d.pop("bucket")

        endpoint = d.pop("endpoint", UNSET)

        force_path_style = d.pop("forcePathStyle", UNSET)

        prefix = d.pop("prefix", UNSET)

        region = d.pop("region", UNSET)

        dataset_export_s3_config = cls(
            access_key_id=access_key_id,
            bucket=bucket,
            endpoint=endpoint,
            force_path_style=force_path_style,
            prefix=prefix,
            region=region,
        )

        return dataset_export_s3_config
