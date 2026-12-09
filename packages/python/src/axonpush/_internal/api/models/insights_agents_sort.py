from enum import Enum


class InsightsAgentsSort(str, Enum):
    FAILURES = "failures"
    P95 = "p95"
    RUNS = "runs"

    def __str__(self) -> str:
        return str(self.value)
