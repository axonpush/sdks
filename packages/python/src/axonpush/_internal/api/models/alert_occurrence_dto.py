from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.alert_occurrence_dto_level import AlertOccurrenceDTOLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="AlertOccurrenceDTO")


@_attrs_define
class AlertOccurrenceDTO:
    """
    Attributes:
        fired_at (str):
        level (AlertOccurrenceDTOLevel): The level the rule moved to; ok is a recovery
        metric (str):
        occurrence_id (str):
        state (str):
        threshold (float):
        value (float):
        baseline (float | Unset): Anomaly mode: the median of the rule's history
        message (str | Unset):
        summary (str | Unset): The message in plain English
        zscore (float | Unset): Anomaly mode: robust deviations from the baseline
    """

    fired_at: str
    level: AlertOccurrenceDTOLevel
    metric: str
    occurrence_id: str
    state: str
    threshold: float
    value: float
    baseline: float | Unset = UNSET
    message: str | Unset = UNSET
    summary: str | Unset = UNSET
    zscore: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        fired_at = self.fired_at

        level = self.level.value

        metric = self.metric

        occurrence_id = self.occurrence_id

        state = self.state

        threshold = self.threshold

        value = self.value

        baseline = self.baseline

        message = self.message

        summary = self.summary

        zscore = self.zscore

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "firedAt": fired_at,
                "level": level,
                "metric": metric,
                "occurrenceId": occurrence_id,
                "state": state,
                "threshold": threshold,
                "value": value,
            }
        )
        if baseline is not UNSET:
            field_dict["baseline"] = baseline
        if message is not UNSET:
            field_dict["message"] = message
        if summary is not UNSET:
            field_dict["summary"] = summary
        if zscore is not UNSET:
            field_dict["zscore"] = zscore

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fired_at = d.pop("firedAt")

        level = AlertOccurrenceDTOLevel(d.pop("level"))

        metric = d.pop("metric")

        occurrence_id = d.pop("occurrenceId")

        state = d.pop("state")

        threshold = d.pop("threshold")

        value = d.pop("value")

        baseline = d.pop("baseline", UNSET)

        message = d.pop("message", UNSET)

        summary = d.pop("summary", UNSET)

        zscore = d.pop("zscore", UNSET)

        alert_occurrence_dto = cls(
            fired_at=fired_at,
            level=level,
            metric=metric,
            occurrence_id=occurrence_id,
            state=state,
            threshold=threshold,
            value=value,
            baseline=baseline,
            message=message,
            summary=summary,
            zscore=zscore,
        )

        return alert_occurrence_dto
