from enum import Enum


class KeyDecisionDecision(str, Enum):
    REVOKE = "revoke"
    TRANSFER = "transfer"

    def __str__(self) -> str:
        return str(self.value)
