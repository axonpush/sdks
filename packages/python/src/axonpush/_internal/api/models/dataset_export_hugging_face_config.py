from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatasetExportHuggingFaceConfig")


@_attrs_define
class DatasetExportHuggingFaceConfig:
    """
    Attributes:
        private (bool): Create the repository as private when it does not exist
        repo (str): owner/name
        branch (str | Unset): Defaults to main
    """

    private: bool
    repo: str
    branch: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        private = self.private

        repo = self.repo

        branch = self.branch

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "private": private,
                "repo": repo,
            }
        )
        if branch is not UNSET:
            field_dict["branch"] = branch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        private = d.pop("private")

        repo = d.pop("repo")

        branch = d.pop("branch", UNSET)

        dataset_export_hugging_face_config = cls(
            private=private,
            repo=repo,
            branch=branch,
        )

        return dataset_export_hugging_face_config
