from enum import Enum


class StartersBodyStatus(str, Enum):
    AUTOMATIC = "automatic"
    DONE = "done"
    OFFERED = "offered"

    def __str__(self) -> str:
        return str(self.value)
