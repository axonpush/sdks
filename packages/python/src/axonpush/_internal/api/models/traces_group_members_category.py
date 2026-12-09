from enum import Enum


class TracesGroupMembersCategory(str, Enum):
    AGENT = "agent"
    ALL = "all"
    APPLICATION = "application"

    def __str__(self) -> str:
        return str(self.value)
