from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.score_config_dto import ScoreConfigDTO


T = TypeVar("T", bound="ConfigsOutputBody")


@_attrs_define
class ConfigsOutputBody:
    """
    Attributes:
        configs (list[ScoreConfigDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    configs: list[ScoreConfigDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.score_config_dto import ScoreConfigDTO

        configs: list[dict[str, Any]] | None
        if isinstance(self.configs, list):
            configs = []
            for configs_type_0_item_data in self.configs:
                configs_type_0_item = configs_type_0_item_data.to_dict()
                configs.append(configs_type_0_item)

        else:
            configs = self.configs

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "configs": configs,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.score_config_dto import ScoreConfigDTO

        d = dict(src_dict)

        def _parse_configs(data: object) -> list[ScoreConfigDTO] | None:
            if data is None:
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
            return cast(list[ScoreConfigDTO] | None, data)

        configs = _parse_configs(d.pop("configs"))

        schema = d.pop("$schema", UNSET)

        configs_output_body = cls(
            configs=configs,
            schema=schema,
        )

        return configs_output_body
