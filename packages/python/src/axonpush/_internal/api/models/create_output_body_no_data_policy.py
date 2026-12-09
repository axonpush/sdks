from enum import Enum


class CreateOutputBodyNoDataPolicy(str, Enum):
    ALERT = "alert"
    KEEP = "keep"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)
