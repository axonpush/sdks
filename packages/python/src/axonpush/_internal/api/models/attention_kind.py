from enum import Enum


class AttentionKind(str, Enum):
    ALERT = "alert"
    JOB_FAILING = "job_failing"
    MISSED_COMMITMENT = "missed_commitment"
    NEW_ISSUE = "new_issue"
    SERVICES_SILENT = "services_silent"
    SERVICE_SILENT = "service_silent"
    TELEMETRY_LOST = "telemetry_lost"

    def __str__(self) -> str:
        return str(self.value)
