from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.job_result_counts import JobResultCounts
    from ..models.model_work import ModelWork
    from ..models.tool_work import ToolWork


T = TypeVar("T", bound="Work")


@_attrs_define
class Work:
    """
    Attributes:
        jobs (JobResultCounts):
        models (ModelWork):
        tools (ToolWork):
    """

    jobs: JobResultCounts
    models: ModelWork
    tools: ToolWork

    def to_dict(self) -> dict[str, Any]:
        from ..models.job_result_counts import JobResultCounts
        from ..models.model_work import ModelWork
        from ..models.tool_work import ToolWork

        jobs = self.jobs.to_dict()

        models = self.models.to_dict()

        tools = self.tools.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "jobs": jobs,
                "models": models,
                "tools": tools,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.job_result_counts import JobResultCounts
        from ..models.model_work import ModelWork
        from ..models.tool_work import ToolWork

        d = dict(src_dict)
        jobs = JobResultCounts.from_dict(d.pop("jobs"))

        models = ModelWork.from_dict(d.pop("models"))

        tools = ToolWork.from_dict(d.pop("tools"))

        work = cls(
            jobs=jobs,
            models=models,
            tools=tools,
        )

        return work
