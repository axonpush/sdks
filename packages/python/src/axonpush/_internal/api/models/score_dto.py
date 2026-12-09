from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.score_dto_data_type import ScoreDTODataType
from ..models.score_dto_source import ScoreDTOSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScoreDTO")


@_attrs_define
class ScoreDTO:
    """
    Attributes:
        created_at (str):
        data_type (ScoreDTODataType):
        id (str):
        name (str):
        source (ScoreDTOSource):
        schema (str | Unset): A URL to the JSON Schema for this object.
        author_id (str | Unset):
        comment (str | Unset):
        config_id (str | Unset):
        dataset_item_id (str | Unset):
        evaluator_id (str | Unset):
        experiment_id (str | Unset):
        queue_id (str | Unset):
        response_id (str | Unset):
        session_id (str | Unset):
        span_id (str | Unset):
        string_value (str | Unset): Category, label, text or corrected output
        trace_id (str | Unset):
        updated_at (str | Unset):
        value (float | Unset): Numeric value; 1 or 0 for booleans
    """

    created_at: str
    data_type: ScoreDTODataType
    id: str
    name: str
    source: ScoreDTOSource
    schema: str | Unset = UNSET
    author_id: str | Unset = UNSET
    comment: str | Unset = UNSET
    config_id: str | Unset = UNSET
    dataset_item_id: str | Unset = UNSET
    evaluator_id: str | Unset = UNSET
    experiment_id: str | Unset = UNSET
    queue_id: str | Unset = UNSET
    response_id: str | Unset = UNSET
    session_id: str | Unset = UNSET
    span_id: str | Unset = UNSET
    string_value: str | Unset = UNSET
    trace_id: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    value: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        data_type = self.data_type.value

        id = self.id

        name = self.name

        source = self.source.value

        schema = self.schema

        author_id = self.author_id

        comment = self.comment

        config_id = self.config_id

        dataset_item_id = self.dataset_item_id

        evaluator_id = self.evaluator_id

        experiment_id = self.experiment_id

        queue_id = self.queue_id

        response_id = self.response_id

        session_id = self.session_id

        span_id = self.span_id

        string_value = self.string_value

        trace_id = self.trace_id

        updated_at = self.updated_at

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdAt": created_at,
                "dataType": data_type,
                "id": id,
                "name": name,
                "source": source,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if author_id is not UNSET:
            field_dict["authorId"] = author_id
        if comment is not UNSET:
            field_dict["comment"] = comment
        if config_id is not UNSET:
            field_dict["configId"] = config_id
        if dataset_item_id is not UNSET:
            field_dict["datasetItemId"] = dataset_item_id
        if evaluator_id is not UNSET:
            field_dict["evaluatorId"] = evaluator_id
        if experiment_id is not UNSET:
            field_dict["experimentId"] = experiment_id
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if response_id is not UNSET:
            field_dict["responseId"] = response_id
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if string_value is not UNSET:
            field_dict["stringValue"] = string_value
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("createdAt")

        data_type = ScoreDTODataType(d.pop("dataType"))

        id = d.pop("id")

        name = d.pop("name")

        source = ScoreDTOSource(d.pop("source"))

        schema = d.pop("$schema", UNSET)

        author_id = d.pop("authorId", UNSET)

        comment = d.pop("comment", UNSET)

        config_id = d.pop("configId", UNSET)

        dataset_item_id = d.pop("datasetItemId", UNSET)

        evaluator_id = d.pop("evaluatorId", UNSET)

        experiment_id = d.pop("experimentId", UNSET)

        queue_id = d.pop("queueId", UNSET)

        response_id = d.pop("responseId", UNSET)

        session_id = d.pop("sessionId", UNSET)

        span_id = d.pop("spanId", UNSET)

        string_value = d.pop("stringValue", UNSET)

        trace_id = d.pop("traceId", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        value = d.pop("value", UNSET)

        score_dto = cls(
            created_at=created_at,
            data_type=data_type,
            id=id,
            name=name,
            source=source,
            schema=schema,
            author_id=author_id,
            comment=comment,
            config_id=config_id,
            dataset_item_id=dataset_item_id,
            evaluator_id=evaluator_id,
            experiment_id=experiment_id,
            queue_id=queue_id,
            response_id=response_id,
            session_id=session_id,
            span_id=span_id,
            string_value=string_value,
            trace_id=trace_id,
            updated_at=updated_at,
            value=value,
        )

        return score_dto
