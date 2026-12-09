from enum import Enum


class TracesGroupsBy(str, Enum):
    AGENT = "agent"
    CLIENT = "client"
    OPERATION_RESULT = "operation_result"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
