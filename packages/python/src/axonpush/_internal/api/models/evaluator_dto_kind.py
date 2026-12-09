from enum import Enum


class EvaluatorDTOKind(str, Enum):
    CODE = "code"
    LLM_JUDGE = "llm_judge"

    def __str__(self) -> str:
        return str(self.value)
