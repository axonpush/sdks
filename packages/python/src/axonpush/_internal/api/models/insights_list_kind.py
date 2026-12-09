from enum import Enum


class InsightsListKind(str, Enum):
    COST_REGRESSION = "cost_regression"
    LATENCY_REGRESSION = "latency_regression"
    REFUSALS = "refusals"
    RETRY_LOOP = "retry_loop"
    TOOL_FAILURES = "tool_failures"
    WASTED_SPEND = "wasted_spend"

    def __str__(self) -> str:
        return str(self.value)
