from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.starters_body_status import StartersBodyStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.starter_dto import StarterDTO


T = TypeVar("T", bound="StartersBody")


@_attrs_define
class StartersBody:
    """
    Attributes:
        environment (str):
        environment_id (str): Empty when no environment is marked as production
        starters (list[StarterDTO] | None):
        status (StartersBodyStatus): automatic: they turn on when production first sends data; offered: nothing is on
            until someone turns it on; done: someone or the first production data decided
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    environment: str
    environment_id: str
    starters: list[StarterDTO] | None
    status: StartersBodyStatus
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.starter_dto import StarterDTO

        environment = self.environment

        environment_id = self.environment_id

        starters: list[dict[str, Any]] | None
        if isinstance(self.starters, list):
            starters = []
            for starters_type_0_item_data in self.starters:
                starters_type_0_item = starters_type_0_item_data.to_dict()
                starters.append(starters_type_0_item)

        else:
            starters = self.starters

        status = self.status.value

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment": environment,
                "environmentId": environment_id,
                "starters": starters,
                "status": status,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.starter_dto import StarterDTO

        d = dict(src_dict)
        environment = d.pop("environment")

        environment_id = d.pop("environmentId")

        def _parse_starters(data: object) -> list[StarterDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                starters_type_0 = []
                _starters_type_0 = data
                for starters_type_0_item_data in _starters_type_0:
                    starters_type_0_item = StarterDTO.from_dict(
                        starters_type_0_item_data
                    )

                    starters_type_0.append(starters_type_0_item)

                return starters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[StarterDTO] | None, data)

        starters = _parse_starters(d.pop("starters"))

        status = StartersBodyStatus(d.pop("status"))

        schema = d.pop("$schema", UNSET)

        starters_body = cls(
            environment=environment,
            environment_id=environment_id,
            starters=starters,
            status=status,
            schema=schema,
        )

        return starters_body
