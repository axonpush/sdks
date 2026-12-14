from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.failure_reason import FailureReason
    from ..models.prompt_version import PromptVersion
    from ..models.release import Release


T = TypeVar("T", bound="Changes")


@_attrs_define
class Changes:
    """
    Attributes:
        models_added (list[str] | None):
        models_dropped (list[str] | None):
        new_error_groups (list[FailureReason] | None):
        prompt_versions (list[PromptVersion] | None):
        releases (list[Release] | None):
    """

    models_added: list[str] | None
    models_dropped: list[str] | None
    new_error_groups: list[FailureReason] | None
    prompt_versions: list[PromptVersion] | None
    releases: list[Release] | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.failure_reason import FailureReason
        from ..models.prompt_version import PromptVersion
        from ..models.release import Release

        models_added: list[str] | None
        if isinstance(self.models_added, list):
            models_added = self.models_added

        else:
            models_added = self.models_added

        models_dropped: list[str] | None
        if isinstance(self.models_dropped, list):
            models_dropped = self.models_dropped

        else:
            models_dropped = self.models_dropped

        new_error_groups: list[dict[str, Any]] | None
        if isinstance(self.new_error_groups, list):
            new_error_groups = []
            for new_error_groups_type_0_item_data in self.new_error_groups:
                new_error_groups_type_0_item = (
                    new_error_groups_type_0_item_data.to_dict()
                )
                new_error_groups.append(new_error_groups_type_0_item)

        else:
            new_error_groups = self.new_error_groups

        prompt_versions: list[dict[str, Any]] | None
        if isinstance(self.prompt_versions, list):
            prompt_versions = []
            for prompt_versions_type_0_item_data in self.prompt_versions:
                prompt_versions_type_0_item = prompt_versions_type_0_item_data.to_dict()
                prompt_versions.append(prompt_versions_type_0_item)

        else:
            prompt_versions = self.prompt_versions

        releases: list[dict[str, Any]] | None
        if isinstance(self.releases, list):
            releases = []
            for releases_type_0_item_data in self.releases:
                releases_type_0_item = releases_type_0_item_data.to_dict()
                releases.append(releases_type_0_item)

        else:
            releases = self.releases

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "modelsAdded": models_added,
                "modelsDropped": models_dropped,
                "newErrorGroups": new_error_groups,
                "promptVersions": prompt_versions,
                "releases": releases,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failure_reason import FailureReason
        from ..models.prompt_version import PromptVersion
        from ..models.release import Release

        d = dict(src_dict)

        def _parse_models_added(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_added_type_0 = cast(list[str], data)

                return models_added_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        models_added = _parse_models_added(d.pop("modelsAdded"))

        def _parse_models_dropped(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_dropped_type_0 = cast(list[str], data)

                return models_dropped_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        models_dropped = _parse_models_dropped(d.pop("modelsDropped"))

        def _parse_new_error_groups(data: object) -> list[FailureReason] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                new_error_groups_type_0 = []
                _new_error_groups_type_0 = data
                for new_error_groups_type_0_item_data in _new_error_groups_type_0:
                    new_error_groups_type_0_item = FailureReason.from_dict(
                        new_error_groups_type_0_item_data
                    )

                    new_error_groups_type_0.append(new_error_groups_type_0_item)

                return new_error_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FailureReason] | None, data)

        new_error_groups = _parse_new_error_groups(d.pop("newErrorGroups"))

        def _parse_prompt_versions(data: object) -> list[PromptVersion] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prompt_versions_type_0 = []
                _prompt_versions_type_0 = data
                for prompt_versions_type_0_item_data in _prompt_versions_type_0:
                    prompt_versions_type_0_item = PromptVersion.from_dict(
                        prompt_versions_type_0_item_data
                    )

                    prompt_versions_type_0.append(prompt_versions_type_0_item)

                return prompt_versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PromptVersion] | None, data)

        prompt_versions = _parse_prompt_versions(d.pop("promptVersions"))

        def _parse_releases(data: object) -> list[Release] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                releases_type_0 = []
                _releases_type_0 = data
                for releases_type_0_item_data in _releases_type_0:
                    releases_type_0_item = Release.from_dict(releases_type_0_item_data)

                    releases_type_0.append(releases_type_0_item)

                return releases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Release] | None, data)

        releases = _parse_releases(d.pop("releases"))

        changes = cls(
            models_added=models_added,
            models_dropped=models_dropped,
            new_error_groups=new_error_groups,
            prompt_versions=prompt_versions,
            releases=releases,
        )

        return changes
