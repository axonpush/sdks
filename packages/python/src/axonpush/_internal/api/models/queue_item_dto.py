from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.queue_item_dto_object_type import QueueItemDTOObjectType
from ..models.queue_item_dto_status import QueueItemDTOStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="QueueItemDTO")


@_attrs_define
class QueueItemDTO:
    """
    Attributes:
        created_at (str):
        id (str):
        object_type (QueueItemDTOObjectType):
        queue_id (str):
        review_count (int):
        status (QueueItemDTOStatus):
        assignee_id (str | Unset):
        completed_at (str | Unset):
        locked_by (str | Unset):
        session_id (str | Unset):
        span_id (str | Unset):
        trace_id (str | Unset):
    """

    created_at: str
    id: str
    object_type: QueueItemDTOObjectType
    queue_id: str
    review_count: int
    status: QueueItemDTOStatus
    assignee_id: str | Unset = UNSET
    completed_at: str | Unset = UNSET
    locked_by: str | Unset = UNSET
    session_id: str | Unset = UNSET
    span_id: str | Unset = UNSET
    trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        id = self.id

        object_type = self.object_type.value

        queue_id = self.queue_id

        review_count = self.review_count

        status = self.status.value

        assignee_id = self.assignee_id

        completed_at = self.completed_at

        locked_by = self.locked_by

        session_id = self.session_id

        span_id = self.span_id

        trace_id = self.trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "id": id,
                "objectType": object_type,
                "queueId": queue_id,
                "reviewCount": review_count,
                "status": status,
            }
        )
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if locked_by is not UNSET:
            field_dict["lockedBy"] = locked_by
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("createdAt")

        id = d.pop("id")

        object_type = QueueItemDTOObjectType(d.pop("objectType"))

        queue_id = d.pop("queueId")

        review_count = d.pop("reviewCount")

        status = QueueItemDTOStatus(d.pop("status"))

        assignee_id = d.pop("assigneeId", UNSET)

        completed_at = d.pop("completedAt", UNSET)

        locked_by = d.pop("lockedBy", UNSET)

        session_id = d.pop("sessionId", UNSET)

        span_id = d.pop("spanId", UNSET)

        trace_id = d.pop("traceId", UNSET)

        queue_item_dto = cls(
            created_at=created_at,
            id=id,
            object_type=object_type,
            queue_id=queue_id,
            review_count=review_count,
            status=status,
            assignee_id=assignee_id,
            completed_at=completed_at,
            locked_by=locked_by,
            session_id=session_id,
            span_id=span_id,
            trace_id=trace_id,
        )

        return queue_item_dto
