from enum import Enum


class PointsWriteResultStatus(str, Enum):
    APPLIED = "applied"
    DUPLICATE = "duplicate"

    def __str__(self) -> str:
        return str(self.value)
