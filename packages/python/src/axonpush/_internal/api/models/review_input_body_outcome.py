from enum import Enum


class ReviewInputBodyOutcome(str, Enum):
    COMPLETED = "completed"
    SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)
