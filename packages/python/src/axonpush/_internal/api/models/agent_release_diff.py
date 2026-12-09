from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_release_diff_status import AgentReleaseDiffStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_release_profile import AgentReleaseProfile
    from ..models.component_change import ComponentChange


T = TypeVar("T", bound="AgentReleaseDiff")


@_attrs_define
class AgentReleaseDiff:
    """
    Attributes:
        agent_name (str):
        changes (list[ComponentChange] | None):
        status (AgentReleaseDiffStatus):
        baseline (AgentReleaseProfile | Unset):
        current (AgentReleaseProfile | Unset):
    """

    agent_name: str
    changes: list[ComponentChange] | None
    status: AgentReleaseDiffStatus
    baseline: AgentReleaseProfile | Unset = UNSET
    current: AgentReleaseProfile | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_release_profile import AgentReleaseProfile
        from ..models.component_change import ComponentChange

        agent_name = self.agent_name

        changes: list[dict[str, Any]] | None
        if isinstance(self.changes, list):
            changes = []
            for changes_type_0_item_data in self.changes:
                changes_type_0_item = changes_type_0_item_data.to_dict()
                changes.append(changes_type_0_item)

        else:
            changes = self.changes

        status = self.status.value

        baseline: dict[str, Any] | Unset = UNSET
        if not isinstance(self.baseline, Unset):
            baseline = self.baseline.to_dict()

        current: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current, Unset):
            current = self.current.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agentName": agent_name,
                "changes": changes,
                "status": status,
            }
        )
        if baseline is not UNSET:
            field_dict["baseline"] = baseline
        if current is not UNSET:
            field_dict["current"] = current

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_release_profile import AgentReleaseProfile
        from ..models.component_change import ComponentChange

        d = dict(src_dict)
        agent_name = d.pop("agentName")

        def _parse_changes(data: object) -> list[ComponentChange] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                changes_type_0 = []
                _changes_type_0 = data
                for changes_type_0_item_data in _changes_type_0:
                    changes_type_0_item = ComponentChange.from_dict(
                        changes_type_0_item_data
                    )

                    changes_type_0.append(changes_type_0_item)

                return changes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ComponentChange] | None, data)

        changes = _parse_changes(d.pop("changes"))

        status = AgentReleaseDiffStatus(d.pop("status"))

        _baseline = d.pop("baseline", UNSET)
        baseline: AgentReleaseProfile | Unset
        if isinstance(_baseline, Unset):
            baseline = UNSET
        else:
            baseline = AgentReleaseProfile.from_dict(_baseline)

        _current = d.pop("current", UNSET)
        current: AgentReleaseProfile | Unset
        if isinstance(_current, Unset):
            current = UNSET
        else:
            current = AgentReleaseProfile.from_dict(_current)

        agent_release_diff = cls(
            agent_name=agent_name,
            changes=changes,
            status=status,
            baseline=baseline,
            current=current,
        )

        return agent_release_diff
