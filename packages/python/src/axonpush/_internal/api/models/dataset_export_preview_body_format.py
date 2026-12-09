from enum import Enum


class DatasetExportPreviewBodyFormat(str, Enum):
    ANTHROPIC_MESSAGES = "anthropic_messages"
    HUGGINGFACE = "huggingface"
    OPENAI_CHAT = "openai_chat"
    OTLP_JSON = "otlp_json"
    PARQUET = "parquet"
    SHAREGPT = "sharegpt"
    TRAJECTORY = "trajectory"

    def __str__(self) -> str:
        return str(self.value)
