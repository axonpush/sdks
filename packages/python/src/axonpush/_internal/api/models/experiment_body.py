from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.experiment_target import ExperimentTarget


T = TypeVar("T", bound="ExperimentBody")


@_attrs_define
class ExperimentBody:
    """
    Attributes:
        dataset_id (str):
        name (str):
        target (ExperimentTarget):
        schema (str | Unset): A URL to the JSON Schema for this object.
        baseline_id (str | Unset): An earlier experiment to compare against
        dataset_version (int | Unset): 0 runs the latest version
        description (str | Unset):
        evaluator_ids (list[str] | None | Unset):
    """

    dataset_id: str
    name: str
    target: ExperimentTarget
    schema: str | Unset = UNSET
    baseline_id: str | Unset = UNSET
    dataset_version: int | Unset = UNSET
    description: str | Unset = UNSET
    evaluator_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.experiment_target import ExperimentTarget

        dataset_id = self.dataset_id

        name = self.name

        target = self.target.to_dict()

        schema = self.schema

        baseline_id = self.baseline_id

        dataset_version = self.dataset_version

        description = self.description

        evaluator_ids: list[str] | None | Unset
        if isinstance(self.evaluator_ids, Unset):
            evaluator_ids = UNSET
        elif isinstance(self.evaluator_ids, list):
            evaluator_ids = self.evaluator_ids

        else:
            evaluator_ids = self.evaluator_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "datasetId": dataset_id,
                "name": name,
                "target": target,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if baseline_id is not UNSET:
            field_dict["baselineId"] = baseline_id
        if dataset_version is not UNSET:
            field_dict["datasetVersion"] = dataset_version
        if description is not UNSET:
            field_dict["description"] = description
        if evaluator_ids is not UNSET:
            field_dict["evaluatorIds"] = evaluator_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experiment_target import ExperimentTarget

        d = dict(src_dict)
        dataset_id = d.pop("datasetId")

        name = d.pop("name")

        target = ExperimentTarget.from_dict(d.pop("target"))

        schema = d.pop("$schema", UNSET)

        baseline_id = d.pop("baselineId", UNSET)

        dataset_version = d.pop("datasetVersion", UNSET)

        description = d.pop("description", UNSET)

        def _parse_evaluator_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                evaluator_ids_type_0 = cast(list[str], data)

                return evaluator_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        evaluator_ids = _parse_evaluator_ids(d.pop("evaluatorIds", UNSET))

        experiment_body = cls(
            dataset_id=dataset_id,
            name=name,
            target=target,
            schema=schema,
            baseline_id=baseline_id,
            dataset_version=dataset_version,
            description=description,
            evaluator_ids=evaluator_ids,
        )

        return experiment_body
