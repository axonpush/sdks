from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evaluator_body_kind import EvaluatorBodyKind
from ..models.evaluator_body_level import EvaluatorBodyLevel
from ..models.evaluator_body_trigger import EvaluatorBodyTrigger
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.code_config import CodeConfig
    from ..models.evaluator_filters import EvaluatorFilters
    from ..models.judge_config import JudgeConfig


T = TypeVar("T", bound="EvaluatorBody")


@_attrs_define
class EvaluatorBody:
    """
    Attributes:
        enabled (bool):
        filters (EvaluatorFilters):
        kind (EvaluatorBodyKind):
        level (EvaluatorBodyLevel): What one evaluation looks at
        name (str):
        sampling_rate (float): Share of matching targets to evaluate
        score_name (str):
        trigger (EvaluatorBodyTrigger): ingest evaluates new targets as they arrive; schedule sweeps a lookback window
            on a cron schedule
        schema (str | Unset): A URL to the JSON Schema for this object.
        code (CodeConfig | Unset):
        description (str | Unset):
        judge (JudgeConfig | Unset):
        lookback_minutes (int | Unset):
        schedule (str | Unset): Cron expression for schedule triggers, e.g. 0 * * * *
        score_config_id (str | Unset):
    """

    enabled: bool
    filters: EvaluatorFilters
    kind: EvaluatorBodyKind
    level: EvaluatorBodyLevel
    name: str
    sampling_rate: float
    score_name: str
    trigger: EvaluatorBodyTrigger
    schema: str | Unset = UNSET
    code: CodeConfig | Unset = UNSET
    description: str | Unset = UNSET
    judge: JudgeConfig | Unset = UNSET
    lookback_minutes: int | Unset = UNSET
    schedule: str | Unset = UNSET
    score_config_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.code_config import CodeConfig
        from ..models.evaluator_filters import EvaluatorFilters
        from ..models.judge_config import JudgeConfig

        enabled = self.enabled

        filters = self.filters.to_dict()

        kind = self.kind.value

        level = self.level.value

        name = self.name

        sampling_rate = self.sampling_rate

        score_name = self.score_name

        trigger = self.trigger.value

        schema = self.schema

        code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code.to_dict()

        description = self.description

        judge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.judge, Unset):
            judge = self.judge.to_dict()

        lookback_minutes = self.lookback_minutes

        schedule = self.schedule

        score_config_id = self.score_config_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "filters": filters,
                "kind": kind,
                "level": level,
                "name": name,
                "samplingRate": sampling_rate,
                "scoreName": score_name,
                "trigger": trigger,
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
        if lookback_minutes is not UNSET:
            field_dict["lookbackMinutes"] = lookback_minutes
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
        enabled = d.pop("enabled")

        filters = EvaluatorFilters.from_dict(d.pop("filters"))

        kind = EvaluatorBodyKind(d.pop("kind"))

        level = EvaluatorBodyLevel(d.pop("level"))

        name = d.pop("name")

        sampling_rate = d.pop("samplingRate")

        score_name = d.pop("scoreName")

        trigger = EvaluatorBodyTrigger(d.pop("trigger"))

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

        lookback_minutes = d.pop("lookbackMinutes", UNSET)

        schedule = d.pop("schedule", UNSET)

        score_config_id = d.pop("scoreConfigId", UNSET)

        evaluator_body = cls(
            enabled=enabled,
            filters=filters,
            kind=kind,
            level=level,
            name=name,
            sampling_rate=sampling_rate,
            score_name=score_name,
            trigger=trigger,
            schema=schema,
            code=code,
            description=description,
            judge=judge,
            lookback_minutes=lookback_minutes,
            schedule=schedule,
            score_config_id=score_config_id,
        )

        return evaluator_body
