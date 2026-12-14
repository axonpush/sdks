from enum import Enum


class DashboardVariableName(str, Enum):
    ENVIRONMENT = "environment"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
