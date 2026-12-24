from enum import Enum


class HomeUnavailableType0Item(str, Enum):
    ALERTS = "alerts"
    COMMITMENTS = "commitments"
    ENVIRONMENTS = "environments"
    ISSUES = "issues"
    LOSS = "loss"
    RELEASE = "release"
    SERVICES = "services"
    TRAFFIC = "traffic"
    WORK = "work"

    def __str__(self) -> str:
        return str(self.value)
