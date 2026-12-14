from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dashboard_panel_type import DashboardPanelType
from ..models.dashboard_panel_unit import DashboardPanelUnit
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.panel_layout import PanelLayout
    from ..models.panel_threshold import PanelThreshold


T = TypeVar("T", bound="DashboardPanel")


@_attrs_define
class DashboardPanel:
    """
    Attributes:
        id (str): Stable id, unique in the dashboard (lowercase letters, digits, - and _)
        layout (PanelLayout):
        query (str): events.query SQL. $__interval expands to a bin width sized to the time range, as in
            date_bin($__interval, _time)
        title (str):
        type_ (DashboardPanelType): line, area, bar: time series (first column date_bin, optional series column, then
            values). stat: one number (first row, last column). table: any rows. toplist: label column then a value column,
            ranked. heatmap: time bin, bucket, count
        description (str | Unset):
        stacked (bool | Unset): Stack series in area and bar panels
        thresholds (list[PanelThreshold] | None | Unset): Colour stat values and draw reference lines at or above each
            value
        unit (DashboardPanelUnit | Unset): How values are formatted
    """

    id: str
    layout: PanelLayout
    query: str
    title: str
    type_: DashboardPanelType
    description: str | Unset = UNSET
    stacked: bool | Unset = UNSET
    thresholds: list[PanelThreshold] | None | Unset = UNSET
    unit: DashboardPanelUnit | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.panel_layout import PanelLayout
        from ..models.panel_threshold import PanelThreshold

        id = self.id

        layout = self.layout.to_dict()

        query = self.query

        title = self.title

        type_ = self.type_.value

        description = self.description

        stacked = self.stacked

        thresholds: list[dict[str, Any]] | None | Unset
        if isinstance(self.thresholds, Unset):
            thresholds = UNSET
        elif isinstance(self.thresholds, list):
            thresholds = []
            for thresholds_type_0_item_data in self.thresholds:
                thresholds_type_0_item = thresholds_type_0_item_data.to_dict()
                thresholds.append(thresholds_type_0_item)

        else:
            thresholds = self.thresholds

        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "layout": layout,
                "query": query,
                "title": title,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if stacked is not UNSET:
            field_dict["stacked"] = stacked
        if thresholds is not UNSET:
            field_dict["thresholds"] = thresholds
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.panel_layout import PanelLayout
        from ..models.panel_threshold import PanelThreshold

        d = dict(src_dict)
        id = d.pop("id")

        layout = PanelLayout.from_dict(d.pop("layout"))

        query = d.pop("query")

        title = d.pop("title")

        type_ = DashboardPanelType(d.pop("type"))

        description = d.pop("description", UNSET)

        stacked = d.pop("stacked", UNSET)

        def _parse_thresholds(data: object) -> list[PanelThreshold] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                thresholds_type_0 = []
                _thresholds_type_0 = data
                for thresholds_type_0_item_data in _thresholds_type_0:
                    thresholds_type_0_item = PanelThreshold.from_dict(
                        thresholds_type_0_item_data
                    )

                    thresholds_type_0.append(thresholds_type_0_item)

                return thresholds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PanelThreshold] | None | Unset, data)

        thresholds = _parse_thresholds(d.pop("thresholds", UNSET))

        _unit = d.pop("unit", UNSET)
        unit: DashboardPanelUnit | Unset
        if isinstance(_unit, Unset):
            unit = UNSET
        else:
            unit = DashboardPanelUnit(_unit)

        dashboard_panel = cls(
            id=id,
            layout=layout,
            query=query,
            title=title,
            type_=type_,
            description=description,
            stacked=stacked,
            thresholds=thresholds,
            unit=unit,
        )

        return dashboard_panel
