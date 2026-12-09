from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HandoffNodeDTO")


@_attrs_define
class HandoffNodeDTO:
    """
    Attributes:
        agent (str):
        runs (int):
    """

    agent: str
    runs: int

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent

        runs = self.runs

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
                "runs": runs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = d.pop("agent")

        runs = d.pop("runs")

        handoff_node_dto = cls(
            agent=agent,
            runs=runs,
        )

        return handoff_node_dto
