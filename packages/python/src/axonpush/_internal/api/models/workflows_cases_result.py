from enum import Enum


class WorkflowsCasesResult(str, Enum):
    NONE = "none"
    PENDING = "pending"
    SATISFIED = "satisfied"
    UNVERIFIABLE = "unverifiable"
    VIOLATED = "violated"

    def __str__(self) -> str:
        return str(self.value)
