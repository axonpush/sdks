from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.job_dto import JobDTO
    from ..models.job_reason_dto import JobReasonDTO
    from ..models.job_run_dto import JobRunDTO


T = TypeVar("T", bound="JobOutputBody")


@_attrs_define
class JobOutputBody:
    """
    Attributes:
        jobs (list[JobDTO] | None): One entry per service, application and environment that reports the name
        reasons (list[JobReasonDTO] | None): Results that were not a plain success, most frequent first
        runs (list[JobRunDTO] | None): Newest first
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    jobs: list[JobDTO] | None
    reasons: list[JobReasonDTO] | None
    runs: list[JobRunDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.job_dto import JobDTO
        from ..models.job_reason_dto import JobReasonDTO
        from ..models.job_run_dto import JobRunDTO

        jobs: list[dict[str, Any]] | None
        if isinstance(self.jobs, list):
            jobs = []
            for jobs_type_0_item_data in self.jobs:
                jobs_type_0_item = jobs_type_0_item_data.to_dict()
                jobs.append(jobs_type_0_item)

        else:
            jobs = self.jobs

        reasons: list[dict[str, Any]] | None
        if isinstance(self.reasons, list):
            reasons = []
            for reasons_type_0_item_data in self.reasons:
                reasons_type_0_item = reasons_type_0_item_data.to_dict()
                reasons.append(reasons_type_0_item)

        else:
            reasons = self.reasons

        runs: list[dict[str, Any]] | None
        if isinstance(self.runs, list):
            runs = []
            for runs_type_0_item_data in self.runs:
                runs_type_0_item = runs_type_0_item_data.to_dict()
                runs.append(runs_type_0_item)

        else:
            runs = self.runs

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "jobs": jobs,
                "reasons": reasons,
                "runs": runs,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.job_dto import JobDTO
        from ..models.job_reason_dto import JobReasonDTO
        from ..models.job_run_dto import JobRunDTO

        d = dict(src_dict)

        def _parse_jobs(data: object) -> list[JobDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                jobs_type_0 = []
                _jobs_type_0 = data
                for jobs_type_0_item_data in _jobs_type_0:
                    jobs_type_0_item = JobDTO.from_dict(jobs_type_0_item_data)

                    jobs_type_0.append(jobs_type_0_item)

                return jobs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[JobDTO] | None, data)

        jobs = _parse_jobs(d.pop("jobs"))

        def _parse_reasons(data: object) -> list[JobReasonDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reasons_type_0 = []
                _reasons_type_0 = data
                for reasons_type_0_item_data in _reasons_type_0:
                    reasons_type_0_item = JobReasonDTO.from_dict(
                        reasons_type_0_item_data
                    )

                    reasons_type_0.append(reasons_type_0_item)

                return reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[JobReasonDTO] | None, data)

        reasons = _parse_reasons(d.pop("reasons"))

        def _parse_runs(data: object) -> list[JobRunDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                runs_type_0 = []
                _runs_type_0 = data
                for runs_type_0_item_data in _runs_type_0:
                    runs_type_0_item = JobRunDTO.from_dict(runs_type_0_item_data)

                    runs_type_0.append(runs_type_0_item)

                return runs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[JobRunDTO] | None, data)

        runs = _parse_runs(d.pop("runs"))

        schema = d.pop("$schema", UNSET)

        job_output_body = cls(
            jobs=jobs,
            reasons=reasons,
            runs=runs,
            schema=schema,
        )

        return job_output_body
