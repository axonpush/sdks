from enum import Enum


class InsightsToolsSort(str, Enum):
    CALLS = "calls"
    FAILURES = "failures"
    P95 = "p95"

    def __str__(self) -> str:
        return str(self.value)
