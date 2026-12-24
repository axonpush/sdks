from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.spend_dto_bucket import SpendDTOBucket
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.spend_point_dto import SpendPointDTO
    from ..models.spend_reason_dto import SpendReasonDTO
    from ..models.spend_row_dto import SpendRowDTO


T = TypeVar("T", bound="SpendDTO")


@_attrs_define
class SpendDTO:
    """
    Attributes:
        bucket (SpendDTOBucket):
        by_agent (list[SpendRowDTO] | None):
        by_model (list[SpendRowDTO] | None):
        calls (int):
        cost_usd (float):
        failed_runs (int):
        reasons (list[SpendReasonDTO] | None):
        refused_runs (int):
        runs (int):
        series (list[SpendPointDTO] | None):
        since (datetime.datetime):
        tokens (int):
        uncosted_calls (int): Model calls that used tokens but have no known price; their spend is missing from the
            totals
        until (datetime.datetime):
        wasted_cost_usd (float):
        wasted_tokens (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    bucket: SpendDTOBucket
    by_agent: list[SpendRowDTO] | None
    by_model: list[SpendRowDTO] | None
    calls: int
    cost_usd: float
    failed_runs: int
    reasons: list[SpendReasonDTO] | None
    refused_runs: int
    runs: int
    series: list[SpendPointDTO] | None
    since: datetime.datetime
    tokens: int
    uncosted_calls: int
    until: datetime.datetime
    wasted_cost_usd: float
    wasted_tokens: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.spend_point_dto import SpendPointDTO
        from ..models.spend_reason_dto import SpendReasonDTO
        from ..models.spend_row_dto import SpendRowDTO

        bucket = self.bucket.value

        by_agent: list[dict[str, Any]] | None
        if isinstance(self.by_agent, list):
            by_agent = []
            for by_agent_type_0_item_data in self.by_agent:
                by_agent_type_0_item = by_agent_type_0_item_data.to_dict()
                by_agent.append(by_agent_type_0_item)

        else:
            by_agent = self.by_agent

        by_model: list[dict[str, Any]] | None
        if isinstance(self.by_model, list):
            by_model = []
            for by_model_type_0_item_data in self.by_model:
                by_model_type_0_item = by_model_type_0_item_data.to_dict()
                by_model.append(by_model_type_0_item)

        else:
            by_model = self.by_model

        calls = self.calls

        cost_usd = self.cost_usd

        failed_runs = self.failed_runs

        reasons: list[dict[str, Any]] | None
        if isinstance(self.reasons, list):
            reasons = []
            for reasons_type_0_item_data in self.reasons:
                reasons_type_0_item = reasons_type_0_item_data.to_dict()
                reasons.append(reasons_type_0_item)

        else:
            reasons = self.reasons

        refused_runs = self.refused_runs

        runs = self.runs

        series: list[dict[str, Any]] | None
        if isinstance(self.series, list):
            series = []
            for series_type_0_item_data in self.series:
                series_type_0_item = series_type_0_item_data.to_dict()
                series.append(series_type_0_item)

        else:
            series = self.series

        since = self.since.isoformat()

        tokens = self.tokens

        uncosted_calls = self.uncosted_calls

        until = self.until.isoformat()

        wasted_cost_usd = self.wasted_cost_usd

        wasted_tokens = self.wasted_tokens

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucket": bucket,
                "byAgent": by_agent,
                "byModel": by_model,
                "calls": calls,
                "costUsd": cost_usd,
                "failedRuns": failed_runs,
                "reasons": reasons,
                "refusedRuns": refused_runs,
                "runs": runs,
                "series": series,
                "since": since,
                "tokens": tokens,
                "uncostedCalls": uncosted_calls,
                "until": until,
                "wastedCostUsd": wasted_cost_usd,
                "wastedTokens": wasted_tokens,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.spend_point_dto import SpendPointDTO
        from ..models.spend_reason_dto import SpendReasonDTO
        from ..models.spend_row_dto import SpendRowDTO

        d = dict(src_dict)
        bucket = SpendDTOBucket(d.pop("bucket"))

        def _parse_by_agent(data: object) -> list[SpendRowDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_agent_type_0 = []
                _by_agent_type_0 = data
                for by_agent_type_0_item_data in _by_agent_type_0:
                    by_agent_type_0_item = SpendRowDTO.from_dict(
                        by_agent_type_0_item_data
                    )

                    by_agent_type_0.append(by_agent_type_0_item)

                return by_agent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpendRowDTO] | None, data)

        by_agent = _parse_by_agent(d.pop("byAgent"))

        def _parse_by_model(data: object) -> list[SpendRowDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_model_type_0 = []
                _by_model_type_0 = data
                for by_model_type_0_item_data in _by_model_type_0:
                    by_model_type_0_item = SpendRowDTO.from_dict(
                        by_model_type_0_item_data
                    )

                    by_model_type_0.append(by_model_type_0_item)

                return by_model_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpendRowDTO] | None, data)

        by_model = _parse_by_model(d.pop("byModel"))

        calls = d.pop("calls")

        cost_usd = d.pop("costUsd")

        failed_runs = d.pop("failedRuns")

        def _parse_reasons(data: object) -> list[SpendReasonDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reasons_type_0 = []
                _reasons_type_0 = data
                for reasons_type_0_item_data in _reasons_type_0:
                    reasons_type_0_item = SpendReasonDTO.from_dict(
                        reasons_type_0_item_data
                    )

                    reasons_type_0.append(reasons_type_0_item)

                return reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpendReasonDTO] | None, data)

        reasons = _parse_reasons(d.pop("reasons"))

        refused_runs = d.pop("refusedRuns")

        runs = d.pop("runs")

        def _parse_series(data: object) -> list[SpendPointDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in _series_type_0:
                    series_type_0_item = SpendPointDTO.from_dict(
                        series_type_0_item_data
                    )

                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SpendPointDTO] | None, data)

        series = _parse_series(d.pop("series"))

        since = isoparse(d.pop("since"))

        tokens = d.pop("tokens")

        uncosted_calls = d.pop("uncostedCalls")

        until = isoparse(d.pop("until"))

        wasted_cost_usd = d.pop("wastedCostUsd")

        wasted_tokens = d.pop("wastedTokens")

        schema = d.pop("$schema", UNSET)

        spend_dto = cls(
            bucket=bucket,
            by_agent=by_agent,
            by_model=by_model,
            calls=calls,
            cost_usd=cost_usd,
            failed_runs=failed_runs,
            reasons=reasons,
            refused_runs=refused_runs,
            runs=runs,
            series=series,
            since=since,
            tokens=tokens,
            uncosted_calls=uncosted_calls,
            until=until,
            wasted_cost_usd=wasted_cost_usd,
            wasted_tokens=wasted_tokens,
            schema=schema,
        )

        return spend_dto
