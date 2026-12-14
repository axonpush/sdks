from enum import Enum


class DashboardPanelUnit(str, Enum):
    BYTES = "bytes"
    COUNT = "count"
    MS = "ms"
    NONE = "none"
    PERCENT = "percent"
    S = "s"
    TOKENS = "tokens"
    USD = "usd"

    def __str__(self) -> str:
        return str(self.value)
