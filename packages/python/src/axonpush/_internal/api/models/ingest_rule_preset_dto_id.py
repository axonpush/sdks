from enum import Enum


class IngestRulePresetDTOId(str, Enum):
    HEALTH_CHECKS = "health_checks"
    HTTP_CLIENT_INFO = "http_client_info"

    def __str__(self) -> str:
        return str(self.value)
