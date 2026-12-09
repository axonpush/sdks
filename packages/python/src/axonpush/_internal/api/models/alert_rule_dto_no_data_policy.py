from enum import Enum


class AlertRuleDTONoDataPolicy(str, Enum):
    ALERT = "alert"
    KEEP = "keep"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)
