from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dashboard_spec_time_range import DashboardSpecTimeRange
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_panel import DashboardPanel
    from ..models.dashboard_variable import DashboardVariable


T = TypeVar("T", bound="DashboardSpec")


@_attrs_define
class DashboardSpec:
    """
    Attributes:
        panels (list[DashboardPanel] | None): Panels on a 12-column grid
        time_range (DashboardSpecTimeRange | Unset): Default time range shared by every panel; viewers can change it.
            Default 24h
        variables (list[DashboardVariable] | None | Unset): Dashboard-wide filters applied to every panel query. At most
            one of each name
        version (int | Unset): Spec version; always 1 (the default)
    """

    panels: list[DashboardPanel] | None
    time_range: DashboardSpecTimeRange | Unset = UNSET
    variables: list[DashboardVariable] | None | Unset = UNSET
    version: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dashboard_panel import DashboardPanel
        from ..models.dashboard_variable import DashboardVariable

        panels: list[dict[str, Any]] | None
        if isinstance(self.panels, list):
            panels = []
            for panels_type_0_item_data in self.panels:
                panels_type_0_item = panels_type_0_item_data.to_dict()
                panels.append(panels_type_0_item)

        else:
            panels = self.panels

        time_range: str | Unset = UNSET
        if not isinstance(self.time_range, Unset):
            time_range = self.time_range.value

        variables: list[dict[str, Any]] | None | Unset
        if isinstance(self.variables, Unset):
            variables = UNSET
        elif isinstance(self.variables, list):
            variables = []
            for variables_type_0_item_data in self.variables:
                variables_type_0_item = variables_type_0_item_data.to_dict()
                variables.append(variables_type_0_item)

        else:
            variables = self.variables

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "panels": panels,
            }
        )
        if time_range is not UNSET:
            field_dict["timeRange"] = time_range
        if variables is not UNSET:
            field_dict["variables"] = variables
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_panel import DashboardPanel
        from ..models.dashboard_variable import DashboardVariable

        d = dict(src_dict)

        def _parse_panels(data: object) -> list[DashboardPanel] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                panels_type_0 = []
                _panels_type_0 = data
                for panels_type_0_item_data in _panels_type_0:
                    panels_type_0_item = DashboardPanel.from_dict(
                        panels_type_0_item_data
                    )

                    panels_type_0.append(panels_type_0_item)

                return panels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DashboardPanel] | None, data)

        panels = _parse_panels(d.pop("panels"))

        _time_range = d.pop("timeRange", UNSET)
        time_range: DashboardSpecTimeRange | Unset
        if isinstance(_time_range, Unset):
            time_range = UNSET
        else:
            time_range = DashboardSpecTimeRange(_time_range)

        def _parse_variables(data: object) -> list[DashboardVariable] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                variables_type_0 = []
                _variables_type_0 = data
                for variables_type_0_item_data in _variables_type_0:
                    variables_type_0_item = DashboardVariable.from_dict(
                        variables_type_0_item_data
                    )

                    variables_type_0.append(variables_type_0_item)

                return variables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DashboardVariable] | None | Unset, data)

        variables = _parse_variables(d.pop("variables", UNSET))

        version = d.pop("version", UNSET)

        dashboard_spec = cls(
            panels=panels,
            time_range=time_range,
            variables=variables,
            version=version,
        )

        return dashboard_spec
