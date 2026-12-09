from enum import Enum


class AddItemsInputBodyAssign(str, Enum):
    NONE = "none"
    ROUND_ROBIN = "round_robin"

    def __str__(self) -> str:
        return str(self.value)
