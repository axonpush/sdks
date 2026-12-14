from enum import Enum


class CreateInputBody2Metric(str, Enum):
    COST_USD = "cost_usd"
    CRASH_FREE_RATE = "crash_free_rate"
    ERROR_COUNT = "error_count"
    ERROR_RATE = "error_rate"
    LATENCY_MS = "latency_ms"
    LIFECYCLE_OPEN = "lifecycle_open"
    MONITOR_FAILED = "monitor_failed"
    OUTCOME_FAILED = "outcome_failed"
    REFUSAL_RATE = "refusal_rate"
    SCORE = "score"
    TOKENS = "tokens"
    TOOL_FAILURE_RATE = "tool_failure_rate"

    def __str__(self) -> str:
        return str(self.value)
