from enum import Enum


class OffboardMemberInputBodyAction(str, Enum):
    CLIENT = "client"
    REMOVE = "remove"

    def __str__(self) -> str:
        return str(self.value)
