from enum import Enum


class StarterChangeStartersType0Item(str, Enum):
    COMMITMENT_MISSED = "commitment_missed"
    JOB_FAILING = "job_failing"
    NEW_ISSUE = "new_issue"
    SERVICE_SILENT = "service_silent"
    VOLUME_JUMP = "volume_jump"

    def __str__(self) -> str:
        return str(self.value)
