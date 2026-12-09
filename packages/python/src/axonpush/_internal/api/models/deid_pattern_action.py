from enum import Enum


class DeidPatternAction(str, Enum):
    PSEUDONYMISE = "pseudonymise"
    REMOVE = "remove"

    def __str__(self) -> str:
        return str(self.value)
