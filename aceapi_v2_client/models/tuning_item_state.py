from enum import StrEnum


class TuningItemState(StrEnum):
    DECLINED = "declined"
    IN_PROGRESS = "in_progress"
    OPEN = "open"
    TUNED = "tuned"

    def __str__(self) -> str:
        return str(self.value)
