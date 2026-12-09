from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.queue_progress import QueueProgress
    from ..models.score_config_dto import ScoreConfigDTO


T = TypeVar("T", bound="QueueDTO")


@_attrs_define
class QueueDTO:
    """
    Attributes:
        assignees (list[str] | None): User ids who may review; empty means every member
        blind (bool): Reviewers do not see other people's scores while reviewing
        config_ids (list[str] | None):
        created_at (str):
        description (str):
        id (str):
        name (str):
        progress (QueueProgress):
        required_reviews (int): Reviews an item needs before it counts as completed
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        configs (list[ScoreConfigDTO] | None | Unset): The score configurations, on single-queue reads
    """

    assignees: list[str] | None
    blind: bool
    config_ids: list[str] | None
    created_at: str
    description: str
    id: str
    name: str
    progress: QueueProgress
    required_reviews: int
    updated_at: str
    schema: str | Unset = UNSET
    configs: list[ScoreConfigDTO] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.queue_progress import QueueProgress
        from ..models.score_config_dto import ScoreConfigDTO

        assignees: list[str] | None
        if isinstance(self.assignees, list):
            assignees = self.assignees

        else:
            assignees = self.assignees

        blind = self.blind

        config_ids: list[str] | None
        if isinstance(self.config_ids, list):
            config_ids = self.config_ids

        else:
            config_ids = self.config_ids

        created_at = self.created_at

        description = self.description

        id = self.id

        name = self.name

        progress = self.progress.to_dict()

        required_reviews = self.required_reviews

        updated_at = self.updated_at

        schema = self.schema

        configs: list[dict[str, Any]] | None | Unset
        if isinstance(self.configs, Unset):
            configs = UNSET
        elif isinstance(self.configs, list):
            configs = []
            for configs_type_0_item_data in self.configs:
                configs_type_0_item = configs_type_0_item_data.to_dict()
                configs.append(configs_type_0_item)

        else:
            configs = self.configs

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "assignees": assignees,
                "blind": blind,
                "configIds": config_ids,
                "createdAt": created_at,
                "description": description,
                "id": id,
                "name": name,
                "progress": progress,
                "requiredReviews": required_reviews,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if configs is not UNSET:
            field_dict["configs"] = configs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.queue_progress import QueueProgress
        from ..models.score_config_dto import ScoreConfigDTO

        d = dict(src_dict)

        def _parse_assignees(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assignees_type_0 = cast(list[str], data)

                return assignees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        assignees = _parse_assignees(d.pop("assignees"))

        blind = d.pop("blind")

        def _parse_config_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                config_ids_type_0 = cast(list[str], data)

                return config_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        config_ids = _parse_config_ids(d.pop("configIds"))

        created_at = d.pop("createdAt")

        description = d.pop("description")

        id = d.pop("id")

        name = d.pop("name")

        progress = QueueProgress.from_dict(d.pop("progress"))

        required_reviews = d.pop("requiredReviews")

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        def _parse_configs(data: object) -> list[ScoreConfigDTO] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                configs_type_0 = []
                _configs_type_0 = data
                for configs_type_0_item_data in _configs_type_0:
                    configs_type_0_item = ScoreConfigDTO.from_dict(
                        configs_type_0_item_data
                    )

                    configs_type_0.append(configs_type_0_item)

                return configs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScoreConfigDTO] | None | Unset, data)

        configs = _parse_configs(d.pop("configs", UNSET))

        queue_dto = cls(
            assignees=assignees,
            blind=blind,
            config_ids=config_ids,
            created_at=created_at,
            description=description,
            id=id,
            name=name,
            progress=progress,
            required_reviews=required_reviews,
            updated_at=updated_at,
            schema=schema,
            configs=configs,
        )

        return queue_dto
