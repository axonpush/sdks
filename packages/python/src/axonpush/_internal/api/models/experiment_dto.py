from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.experiment_dto_status import ExperimentDTOStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.experiment_summary import ExperimentSummary
    from ..models.experiment_target import ExperimentTarget


T = TypeVar("T", bound="ExperimentDTO")


@_attrs_define
class ExperimentDTO:
    """
    Attributes:
        created_at (str):
        dataset_id (str):
        dataset_version (int):
        description (str):
        done (int): Items finished, failed ones included
        evaluator_ids (list[str] | None):
        failed (int): Items that failed; counted in done too
        id (str):
        name (str):
        status (ExperimentDTOStatus):
        summary (ExperimentSummary):
        target (ExperimentTarget):
        total (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
        baseline_id (str | Unset):
        created_by (str | Unset):
        error (str | Unset):
        finished_at (str | Unset):
        started_at (str | Unset):
    """

    created_at: str
    dataset_id: str
    dataset_version: int
    description: str
    done: int
    evaluator_ids: list[str] | None
    failed: int
    id: str
    name: str
    status: ExperimentDTOStatus
    summary: ExperimentSummary
    target: ExperimentTarget
    total: int
    schema: str | Unset = UNSET
    baseline_id: str | Unset = UNSET
    created_by: str | Unset = UNSET
    error: str | Unset = UNSET
    finished_at: str | Unset = UNSET
    started_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.experiment_summary import ExperimentSummary
        from ..models.experiment_target import ExperimentTarget

        created_at = self.created_at

        dataset_id = self.dataset_id

        dataset_version = self.dataset_version

        description = self.description

        done = self.done

        evaluator_ids: list[str] | None
        if isinstance(self.evaluator_ids, list):
            evaluator_ids = self.evaluator_ids

        else:
            evaluator_ids = self.evaluator_ids

        failed = self.failed

        id = self.id

        name = self.name

        status = self.status.value

        summary = self.summary.to_dict()

        target = self.target.to_dict()

        total = self.total

        schema = self.schema

        baseline_id = self.baseline_id

        created_by = self.created_by

        error = self.error

        finished_at = self.finished_at

        started_at = self.started_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "datasetId": dataset_id,
                "datasetVersion": dataset_version,
                "description": description,
                "done": done,
                "evaluatorIds": evaluator_ids,
                "failed": failed,
                "id": id,
                "name": name,
                "status": status,
                "summary": summary,
                "target": target,
                "total": total,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if baseline_id is not UNSET:
            field_dict["baselineId"] = baseline_id
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if error is not UNSET:
            field_dict["error"] = error
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experiment_summary import ExperimentSummary
        from ..models.experiment_target import ExperimentTarget

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        dataset_id = d.pop("datasetId")

        dataset_version = d.pop("datasetVersion")

        description = d.pop("description")

        done = d.pop("done")

        def _parse_evaluator_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                evaluator_ids_type_0 = cast(list[str], data)

                return evaluator_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        evaluator_ids = _parse_evaluator_ids(d.pop("evaluatorIds"))

        failed = d.pop("failed")

        id = d.pop("id")

        name = d.pop("name")

        status = ExperimentDTOStatus(d.pop("status"))

        summary = ExperimentSummary.from_dict(d.pop("summary"))

        target = ExperimentTarget.from_dict(d.pop("target"))

        total = d.pop("total")

        schema = d.pop("$schema", UNSET)

        baseline_id = d.pop("baselineId", UNSET)

        created_by = d.pop("createdBy", UNSET)

        error = d.pop("error", UNSET)

        finished_at = d.pop("finishedAt", UNSET)

        started_at = d.pop("startedAt", UNSET)

        experiment_dto = cls(
            created_at=created_at,
            dataset_id=dataset_id,
            dataset_version=dataset_version,
            description=description,
            done=done,
            evaluator_ids=evaluator_ids,
            failed=failed,
            id=id,
            name=name,
            status=status,
            summary=summary,
            target=target,
            total=total,
            schema=schema,
            baseline_id=baseline_id,
            created_by=created_by,
            error=error,
            finished_at=finished_at,
            started_at=started_at,
        )

        return experiment_dto
