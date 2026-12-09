from enum import Enum


class DetectorSettingAction(str, Enum):
    KEEP = "keep"
    MASK_READ = "mask_read"
    MASK_WRITE = "mask_write"

    def __str__(self) -> str:
        return str(self.value)
