from enum import Enum


class EnvironmentViewChosen(str, Enum):
    ALL = "all"
    KEY = "key"
    PRODUCTION = "production"
    REQUESTED = "requested"

    def __str__(self) -> str:
        return str(self.value)
