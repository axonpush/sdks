from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tool_stats_dto import ToolStatsDTO


T = TypeVar("T", bound="ToolsDTO")


@_attrs_define
class ToolsDTO:
    """
    Attributes:
        bucket_ms (int):
        calls (int): Calls of every tool, also those the limit left out; failures and rejected count the same calls
        failures (int):
        rejected (int):
        tools (list[ToolStatsDTO] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    bucket_ms: int
    calls: int
    failures: int
    rejected: int
    tools: list[ToolStatsDTO] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.tool_stats_dto import ToolStatsDTO

        bucket_ms = self.bucket_ms

        calls = self.calls

        failures = self.failures

        rejected = self.rejected

        tools: list[dict[str, Any]] | None
        if isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)

        else:
            tools = self.tools

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bucketMs": bucket_ms,
                "calls": calls,
                "failures": failures,
                "rejected": rejected,
                "tools": tools,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tool_stats_dto import ToolStatsDTO

        d = dict(src_dict)
        bucket_ms = d.pop("bucketMs")

        calls = d.pop("calls")

        failures = d.pop("failures")

        rejected = d.pop("rejected")

        def _parse_tools(data: object) -> list[ToolStatsDTO] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in _tools_type_0:
                    tools_type_0_item = ToolStatsDTO.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ToolStatsDTO] | None, data)

        tools = _parse_tools(d.pop("tools"))

        schema = d.pop("$schema", UNSET)

        tools_dto = cls(
            bucket_ms=bucket_ms,
            calls=calls,
            failures=failures,
            rejected=rejected,
            tools=tools,
            schema=schema,
        )

        return tools_dto
