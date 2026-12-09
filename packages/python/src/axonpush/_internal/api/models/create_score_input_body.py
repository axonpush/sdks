from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_score_input_body_data_type import CreateScoreInputBodyDataType
from ..models.create_score_input_body_source import CreateScoreInputBodySource
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateScoreInputBody")


@_attrs_define
class CreateScoreInputBody:
    """
    Attributes:
        value (Any): A number, boolean or string
        schema (str | Unset): A URL to the JSON Schema for this object.
        comment (str | Unset):
        config_id (str | Unset): Score configuration the value must fit; its name is used
        data_type (CreateScoreInputBodyDataType | Unset): Defaults from the value: number numeric, boolean boolean,
            string categorical. correction holds a rewritten output as a string.
        name (str | Unset): Required unless configId is set
        session_id (str | Unset): Conversation or session the score is about
        source (CreateScoreInputBodySource | Unset): Defaults to annotation for dashboard users and api for API keys
        span_id (str | Unset): Span within the trace
        trace_id (str | Unset): Trace the score is about; required unless sessionId is set
    """

    value: Any
    schema: str | Unset = UNSET
    comment: str | Unset = UNSET
    config_id: str | Unset = UNSET
    data_type: CreateScoreInputBodyDataType | Unset = UNSET
    name: str | Unset = UNSET
    session_id: str | Unset = UNSET
    source: CreateScoreInputBodySource | Unset = UNSET
    span_id: str | Unset = UNSET
    trace_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        schema = self.schema

        comment = self.comment

        config_id = self.config_id

        data_type: str | Unset = UNSET
        if not isinstance(self.data_type, Unset):
            data_type = self.data_type.value

        name = self.name

        session_id = self.session_id

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        span_id = self.span_id

        trace_id = self.trace_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if comment is not UNSET:
            field_dict["comment"] = comment
        if config_id is not UNSET:
            field_dict["configId"] = config_id
        if data_type is not UNSET:
            field_dict["dataType"] = data_type
        if name is not UNSET:
            field_dict["name"] = name
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if source is not UNSET:
            field_dict["source"] = source
        if span_id is not UNSET:
            field_dict["spanId"] = span_id
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        schema = d.pop("$schema", UNSET)

        comment = d.pop("comment", UNSET)

        config_id = d.pop("configId", UNSET)

        _data_type = d.pop("dataType", UNSET)
        data_type: CreateScoreInputBodyDataType | Unset
        if isinstance(_data_type, Unset):
            data_type = UNSET
        else:
            data_type = CreateScoreInputBodyDataType(_data_type)

        name = d.pop("name", UNSET)

        session_id = d.pop("sessionId", UNSET)

        _source = d.pop("source", UNSET)
        source: CreateScoreInputBodySource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = CreateScoreInputBodySource(_source)

        span_id = d.pop("spanId", UNSET)

        trace_id = d.pop("traceId", UNSET)

        create_score_input_body = cls(
            value=value,
            schema=schema,
            comment=comment,
            config_id=config_id,
            data_type=data_type,
            name=name,
            session_id=session_id,
            source=source,
            span_id=span_id,
            trace_id=trace_id,
        )

        return create_score_input_body
