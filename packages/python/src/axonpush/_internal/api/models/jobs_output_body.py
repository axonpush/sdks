from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.job_dto import JobDTO
    from ..models.job_result_counts import JobResultCounts


T = TypeVar("T", bound="JobsOutputBody")


@_attrs_define
class JobsOutputBody:
    """
    Attributes:
        jobs (list[JobDTO] | None):
        totals (JobResultCounts):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    jobs: list[JobDTO] | None
    totals: JobResultCounts
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.job_dto import JobDTO
        from ..models.job_result_counts import JobResultCounts

        jobs: list[dict[str, Any]] | None
        if isinstance(self.jobs, list):
            jobs = []
            for jobs_type_0_item_data in self.jobs:
                jobs_type_0_item = jobs_type_0_item_data.to_dict()
                jobs.append(jobs_type_0_item)

        else:
            jobs = self.jobs

        totals = self.totals.to_dict()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "jobs": jobs,
                "totals": totals,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.job_dto import JobDTO
        from ..models.job_result_counts import JobResultCounts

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

        totals = JobResultCounts.from_dict(d.pop("totals"))

        schema = d.pop("$schema", UNSET)

        jobs_output_body = cls(
            jobs=jobs,
            totals=totals,
            schema=schema,
        )

        return jobs_output_body
