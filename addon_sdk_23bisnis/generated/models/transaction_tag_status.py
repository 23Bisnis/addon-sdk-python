from enum import Enum


class TransactionTagStatus(str, Enum):
    DUPLICATE = "duplicate"
    INSERTED = "inserted"

    def __str__(self) -> str:
        return str(self.value)
