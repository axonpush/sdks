from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.changes import Changes
    from ..models.deltas import Deltas
    from ..models.failure_reason import FailureReason
    from ..models.model_spend import ModelSpend
    from ..models.outcomes import Outcomes
    from ..models.sections import Sections
    from ..models.totals import Totals


T = TypeVar("T", bound="ReportData")


@_attrs_define
class ReportData:
    """
    Attributes:
        app_name (str):
        changes (Changes):
        client_name (str):
        deltas (Deltas):
        headlines (list[str] | None):
        outcomes (Outcomes):
        period (str):
        period_end (datetime.datetime):
        period_start (datetime.datetime):
        sections (Sections):
        spend_by_model (list[ModelSpend] | None):
        timezone (str):
        top_failures (list[FailureReason] | None):
        totals (Totals):
        previous (Totals | Unset):
    """

    app_name: str
    changes: Changes
    client_name: str
    deltas: Deltas
    headlines: list[str] | None
    outcomes: Outcomes
    period: str
    period_end: datetime.datetime
    period_start: datetime.datetime
    sections: Sections
    spend_by_model: list[ModelSpend] | None
    timezone: str
    top_failures: list[FailureReason] | None
    totals: Totals
    previous: Totals | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.changes import Changes
        from ..models.deltas import Deltas
        from ..models.failure_reason import FailureReason
        from ..models.model_spend import ModelSpend
        from ..models.outcomes import Outcomes
        from ..models.sections import Sections
        from ..models.totals import Totals

        app_name = self.app_name

        changes = self.changes.to_dict()

        client_name = self.client_name

        deltas = self.deltas.to_dict()

        headlines: list[str] | None
        if isinstance(self.headlines, list):
            headlines = self.headlines

        else:
            headlines = self.headlines

        outcomes = self.outcomes.to_dict()

        period = self.period

        period_end = self.period_end.isoformat()

        period_start = self.period_start.isoformat()

        sections = self.sections.to_dict()

        spend_by_model: list[dict[str, Any]] | None
        if isinstance(self.spend_by_model, list):
            spend_by_model = []
            for spend_by_model_type_0_item_data in self.spend_by_model:
                spend_by_model_type_0_item = spend_by_model_type_0_item_data.to_dict()
                spend_by_model.append(spend_by_model_type_0_item)

        else:
            spend_by_model = self.spend_by_model

        timezone = self.timezone

        top_failures: list[dict[str, Any]] | None
        if isinstance(self.top_failures, list):
            top_failures = []
            for top_failures_type_0_item_data in self.top_failures:
                top_failures_type_0_item = top_failures_type_0_item_data.to_dict()
                top_failures.append(top_failures_type_0_item)

        else:
            top_failures = self.top_failures

        totals = self.totals.to_dict()

        previous: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous, Unset):
            previous = self.previous.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appName": app_name,
                "changes": changes,
                "clientName": client_name,
                "deltas": deltas,
                "headlines": headlines,
                "outcomes": outcomes,
                "period": period,
                "periodEnd": period_end,
                "periodStart": period_start,
                "sections": sections,
                "spendByModel": spend_by_model,
                "timezone": timezone,
                "topFailures": top_failures,
                "totals": totals,
            }
        )
        if previous is not UNSET:
            field_dict["previous"] = previous

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.changes import Changes
        from ..models.deltas import Deltas
        from ..models.failure_reason import FailureReason
        from ..models.model_spend import ModelSpend
        from ..models.outcomes import Outcomes
        from ..models.sections import Sections
        from ..models.totals import Totals

        d = dict(src_dict)
        app_name = d.pop("appName")

        changes = Changes.from_dict(d.pop("changes"))

        client_name = d.pop("clientName")

        deltas = Deltas.from_dict(d.pop("deltas"))

        def _parse_headlines(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                headlines_type_0 = cast(list[str], data)

                return headlines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        headlines = _parse_headlines(d.pop("headlines"))

        outcomes = Outcomes.from_dict(d.pop("outcomes"))

        period = d.pop("period")

        period_end = isoparse(d.pop("periodEnd"))

        period_start = isoparse(d.pop("periodStart"))

        sections = Sections.from_dict(d.pop("sections"))

        def _parse_spend_by_model(data: object) -> list[ModelSpend] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                spend_by_model_type_0 = []
                _spend_by_model_type_0 = data
                for spend_by_model_type_0_item_data in _spend_by_model_type_0:
                    spend_by_model_type_0_item = ModelSpend.from_dict(
                        spend_by_model_type_0_item_data
                    )

                    spend_by_model_type_0.append(spend_by_model_type_0_item)

                return spend_by_model_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ModelSpend] | None, data)

        spend_by_model = _parse_spend_by_model(d.pop("spendByModel"))

        timezone = d.pop("timezone")

        def _parse_top_failures(data: object) -> list[FailureReason] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                top_failures_type_0 = []
                _top_failures_type_0 = data
                for top_failures_type_0_item_data in _top_failures_type_0:
                    top_failures_type_0_item = FailureReason.from_dict(
                        top_failures_type_0_item_data
                    )

                    top_failures_type_0.append(top_failures_type_0_item)

                return top_failures_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FailureReason] | None, data)

        top_failures = _parse_top_failures(d.pop("topFailures"))

        totals = Totals.from_dict(d.pop("totals"))

        _previous = d.pop("previous", UNSET)
        previous: Totals | Unset
        if isinstance(_previous, Unset):
            previous = UNSET
        else:
            previous = Totals.from_dict(_previous)

        report_data = cls(
            app_name=app_name,
            changes=changes,
            client_name=client_name,
            deltas=deltas,
            headlines=headlines,
            outcomes=outcomes,
            period=period,
            period_end=period_end,
            period_start=period_start,
            sections=sections,
            spend_by_model=spend_by_model,
            timezone=timezone,
            top_failures=top_failures,
            totals=totals,
            previous=previous,
        )

        return report_data
