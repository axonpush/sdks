from enum import Enum


class ResolutionSource(str, Enum):
    OVERRIDE = "override"
    REGISTRY = "registry"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
