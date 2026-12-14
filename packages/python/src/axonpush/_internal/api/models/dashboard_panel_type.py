from enum import Enum


class DashboardPanelType(str, Enum):
    AREA = "area"
    BAR = "bar"
    HEATMAP = "heatmap"
    LINE = "line"
    STAT = "stat"
    TABLE = "table"
    TOPLIST = "toplist"

    def __str__(self) -> str:
        return str(self.value)
