from enum import Enum


class SpendReasonDTOReason(str, Enum):
    FAILED_CALL = "failed_call"
    FAILED_RUN = "failed_run"
    REFUSED_RUN = "refused_run"

    def __str__(self) -> str:
        return str(self.value)
