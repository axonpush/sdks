from enum import Enum


class CreateInputBody2NoDataPolicy(str, Enum):
    ALERT = "alert"
    KEEP = "keep"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)
