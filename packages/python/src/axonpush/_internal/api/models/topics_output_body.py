from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.topic_dto import TopicDTO
    from ..models.topic_run_dto import TopicRunDTO


T = TypeVar("T", bound="TopicsOutputBody")


@_attrs_define
class TopicsOutputBody:
    """
    Attributes:
        content_restricted (bool): Labels drawn from what people asked are hidden from callers who cannot read content
        run (TopicRunDTO):
        topics (list[TopicDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    content_restricted: bool
    run: TopicRunDTO
    topics: list[TopicDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.topic_dto import TopicDTO
        from ..models.topic_run_dto import TopicRunDTO

        content_restricted = self.content_restricted

        run = self.run.to_dict()

        topics: list[dict[str, Any]] | None
        if isinstance(self.topics, list):
            topics = []
            for topics_type_0_item_data in self.topics:
                topics_type_0_item = topics_type_0_item_data.to_dict()
                topics.append(topics_type_0_item)

        else:
            topics = self.topics

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "contentRestricted": content_restricted,
                "run": run,
                "topics": topics,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topic_dto import TopicDTO
        from ..models.topic_run_dto import TopicRunDTO

        d = dict(src_dict)
        content_restricted = d.pop("contentRestricted")

        run = TopicRunDTO.from_dict(d.pop("run"))

        def _parse_topics(data: object) -> list[TopicDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                topics_type_0 = []
                _topics_type_0 = data
                for topics_type_0_item_data in _topics_type_0:
                    topics_type_0_item = TopicDTO.from_dict(topics_type_0_item_data)

                    topics_type_0.append(topics_type_0_item)

                return topics_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TopicDTO] | None, data)

        topics = _parse_topics(d.pop("topics"))

        schema = d.pop("$schema", UNSET)

        topics_output_body = cls(
            content_restricted=content_restricted,
            run=run,
            topics=topics,
            schema=schema,
        )

        return topics_output_body
