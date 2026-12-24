from enum import Enum


class ReleasesGetAgentRuns(str, Enum):
    INCLUDE = "include"
    OMIT = "omit"

    def __str__(self) -> str:
        return str(self.value)
