from enum import Enum


class UpdateInputBody1Metric(str, Enum):
    COST_USD = "cost_usd"
    CRASH_FREE_RATE = "crash_free_rate"
    ERROR_COUNT = "error_count"
    ERROR_RATE = "error_rate"
    EVENT_COUNT = "event_count"
    JOB_FAILURES_IN_A_ROW = "job_failures_in_a_row"
    LAST_SEEN_AGE = "last_seen_age"
    LATENCY_MS = "latency_ms"
    LIFECYCLE_OPEN = "lifecycle_open"
    NEW_ISSUE_COUNT = "new_issue_count"
    OUTCOME_FAILED = "outcome_failed"
    REFUSAL_RATE = "refusal_rate"
    SCORE = "score"
    TOKENS = "tokens"
    TOOL_FAILURE_RATE = "tool_failure_rate"

    def __str__(self) -> str:
        return str(self.value)
