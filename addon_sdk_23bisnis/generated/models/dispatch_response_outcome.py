from enum import Enum


class DispatchResponseOutcome(str, Enum):
    DISPATCH_FAILED = "dispatch_failed"
    FAILED_DEFINITIVE = "failed_definitive"
    PENDING = "pending"
    SUCCESS = "success"

    def __str__(self) -> str:
        return str(self.value)
