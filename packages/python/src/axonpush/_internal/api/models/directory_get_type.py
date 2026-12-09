from enum import Enum


class DirectoryGetType(str, Enum):
    AGENT = "agent"
    APIKEY = "apiKey"
    APP = "app"
    APPLICATION = "application"
    CHANNEL = "channel"
    COMPANY = "company"
    DELIVERY = "delivery"
    ENVIRONMENT = "environment"
    JOURNEY = "journey"
    MANDATE = "mandate"
    MEMBER = "member"
    OPERATION = "operation"
    ORG = "org"
    THREAD = "thread"
    USER = "user"
    WORKFLOW = "workflow"
    WORKSPACE = "workspace"

    def __str__(self) -> str:
        return str(self.value)
