from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evaluator_dto_kind import EvaluatorDTOKind
from ..models.evaluator_dto_level import EvaluatorDTOLevel
from ..models.evaluator_dto_trigger import EvaluatorDTOTrigger
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.code_config import CodeConfig
    from ..models.evaluator_filters import EvaluatorFilters
    from ..models.judge_config import JudgeConfig


T = TypeVar("T", bound="EvaluatorDTO")


@_attrs_define
class EvaluatorDTO:
    """
    Attributes:
        created_at (str):
        enabled (bool):
        filters (EvaluatorFilters):
        id (str):
        kind (EvaluatorDTOKind):
        level (EvaluatorDTOLevel): What one evaluation looks at
        name (str):
        runs_failed (int):
        runs_ok (int):
        sampling_rate (float): Share of matching targets to evaluate
        score_name (str):
        trigger (EvaluatorDTOTrigger): ingest evaluates new targets as they arrive; schedule sweeps a lookback window on
            a cron schedule
        updated_at (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        code (CodeConfig | Unset):
        description (str | Unset):
        judge (JudgeConfig | Unset):
        last_error (str | Unset):
        last_run_at (str | Unset):
        lookback_minutes (int | Unset):
        next_run_at (str | Unset):
        schedule (str | Unset): Cron expression for schedule triggers, e.g. 0 * * * *
        score_config_id (str | Unset):
    """

    created_at: str
    enabled: bool
    filters: EvaluatorFilters
    id: str
    kind: EvaluatorDTOKind
    level: EvaluatorDTOLevel
    name: str
    runs_failed: int
    runs_ok: int
    sampling_rate: float
    score_name: str
    trigger: EvaluatorDTOTrigger
    updated_at: str
    schema: str | Unset = UNSET
    code: CodeConfig | Unset = UNSET
    description: str | Unset = UNSET
    judge: JudgeConfig | Unset = UNSET
    last_error: str | Unset = UNSET
    last_run_at: str | Unset = UNSET
    lookback_minutes: int | Unset = UNSET
    next_run_at: str | Unset = UNSET
    schedule: str | Unset = UNSET
    score_config_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.code_config import CodeConfig
        from ..models.evaluator_filters import EvaluatorFilters
        from ..models.judge_config import JudgeConfig

        created_at = self.created_at

        enabled = self.enabled

        filters = self.filters.to_dict()

        id = self.id

        kind = self.kind.value

        level = self.level.value

        name = self.name

        runs_failed = self.runs_failed

        runs_ok = self.runs_ok

        sampling_rate = self.sampling_rate

        score_name = self.score_name

        trigger = self.trigger.value

        updated_at = self.updated_at

        schema = self.schema

        code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code.to_dict()

        description = self.description

        judge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.judge, Unset):
            judge = self.judge.to_dict()

        last_error = self.last_error

        last_run_at = self.last_run_at

        lookback_minutes = self.lookback_minutes

        next_run_at = self.next_run_at

        schedule = self.schedule

        score_config_id = self.score_config_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "enabled": enabled,
                "filters": filters,
                "id": id,
                "kind": kind,
                "level": level,
                "name": name,
                "runsFailed": runs_failed,
                "runsOk": runs_ok,
                "samplingRate": sampling_rate,
                "scoreName": score_name,
                "trigger": trigger,
                "updatedAt": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if code is not UNSET:
            field_dict["code"] = code
        if description is not UNSET:
            field_dict["description"] = description
        if judge is not UNSET:
            field_dict["judge"] = judge
        if last_error is not UNSET:
            field_dict["lastError"] = last_error
        if last_run_at is not UNSET:
            field_dict["lastRunAt"] = last_run_at
        if lookback_minutes is not UNSET:
            field_dict["lookbackMinutes"] = lookback_minutes
        if next_run_at is not UNSET:
            field_dict["nextRunAt"] = next_run_at
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if score_config_id is not UNSET:
            field_dict["scoreConfigId"] = score_config_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.code_config import CodeConfig
        from ..models.evaluator_filters import EvaluatorFilters
        from ..models.judge_config import JudgeConfig

        d = dict(src_dict)
        created_at = d.pop("createdAt")

        enabled = d.pop("enabled")

        filters = EvaluatorFilters.from_dict(d.pop("filters"))

        id = d.pop("id")

        kind = EvaluatorDTOKind(d.pop("kind"))

        level = EvaluatorDTOLevel(d.pop("level"))

        name = d.pop("name")

        runs_failed = d.pop("runsFailed")

        runs_ok = d.pop("runsOk")

        sampling_rate = d.pop("samplingRate")

        score_name = d.pop("scoreName")

        trigger = EvaluatorDTOTrigger(d.pop("trigger"))

        updated_at = d.pop("updatedAt")

        schema = d.pop("$schema", UNSET)

        _code = d.pop("code", UNSET)
        code: CodeConfig | Unset
        if isinstance(_code, Unset):
            code = UNSET
        else:
            code = CodeConfig.from_dict(_code)

        description = d.pop("description", UNSET)

        _judge = d.pop("judge", UNSET)
        judge: JudgeConfig | Unset
        if isinstance(_judge, Unset):
            judge = UNSET
        else:
            judge = JudgeConfig.from_dict(_judge)

        last_error = d.pop("lastError", UNSET)

        last_run_at = d.pop("lastRunAt", UNSET)

        lookback_minutes = d.pop("lookbackMinutes", UNSET)

        next_run_at = d.pop("nextRunAt", UNSET)

        schedule = d.pop("schedule", UNSET)

        score_config_id = d.pop("scoreConfigId", UNSET)

        evaluator_dto = cls(
            created_at=created_at,
            enabled=enabled,
            filters=filters,
            id=id,
            kind=kind,
            level=level,
            name=name,
            runs_failed=runs_failed,
            runs_ok=runs_ok,
            sampling_rate=sampling_rate,
            score_name=score_name,
            trigger=trigger,
            updated_at=updated_at,
            schema=schema,
            code=code,
            description=description,
            judge=judge,
            last_error=last_error,
            last_run_at=last_run_at,
            lookback_minutes=lookback_minutes,
            next_run_at=next_run_at,
            schedule=schedule,
            score_config_id=score_config_id,
        )

        return evaluator_dto
