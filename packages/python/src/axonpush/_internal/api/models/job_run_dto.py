from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.job_attempt_dto import JobAttemptDTO


T = TypeVar("T", bound="JobRunDTO")


@_attrs_define
class JobRunDTO:
    """
    Attributes:
        app_id (str):
        attempts (int):
        environment_id (str):
        history (list[JobAttemptDTO] | None): The last 20 attempts, oldest first
        last_attempt_at (str):
        result (str): Result of the last attempt
        service (str):
        started_at (str): Start of the first attempt
        reason (str | Unset):
        run_id (str | Unset): Empty without content access, or when the job reports no run id and each attempt is its
            own run
    """

    app_id: str
    attempts: int
    environment_id: str
    history: list[JobAttemptDTO] | None
    last_attempt_at: str
    result: str
    service: str
    started_at: str
    reason: str | Unset = UNSET
    run_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.job_attempt_dto import JobAttemptDTO

        app_id = self.app_id

        attempts = self.attempts

        environment_id = self.environment_id

        history: list[dict[str, Any]] | None
        if isinstance(self.history, list):
            history = []
            for history_type_0_item_data in self.history:
                history_type_0_item = history_type_0_item_data.to_dict()
                history.append(history_type_0_item)

        else:
            history = self.history

        last_attempt_at = self.last_attempt_at

        result = self.result

        service = self.service

        started_at = self.started_at

        reason = self.reason

        run_id = self.run_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appId": app_id,
                "attempts": attempts,
                "environmentId": environment_id,
                "history": history,
                "lastAttemptAt": last_attempt_at,
                "result": result,
                "service": service,
                "startedAt": started_at,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if run_id is not UNSET:
            field_dict["runId"] = run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.job_attempt_dto import JobAttemptDTO

        d = dict(src_dict)
        app_id = d.pop("appId")

        attempts = d.pop("attempts")

        environment_id = d.pop("environmentId")

        def _parse_history(data: object) -> list[JobAttemptDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                history_type_0 = []
                _history_type_0 = data
                for history_type_0_item_data in _history_type_0:
                    history_type_0_item = JobAttemptDTO.from_dict(
                        history_type_0_item_data
                    )

                    history_type_0.append(history_type_0_item)

                return history_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[JobAttemptDTO] | None, data)

        history = _parse_history(d.pop("history"))

        last_attempt_at = d.pop("lastAttemptAt")

        result = d.pop("result")

        service = d.pop("service")

        started_at = d.pop("startedAt")

        reason = d.pop("reason", UNSET)

        run_id = d.pop("runId", UNSET)

        job_run_dto = cls(
            app_id=app_id,
            attempts=attempts,
            environment_id=environment_id,
            history=history,
            last_attempt_at=last_attempt_at,
            result=result,
            service=service,
            started_at=started_at,
            reason=reason,
            run_id=run_id,
        )

        return job_run_dto
