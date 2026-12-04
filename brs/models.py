from dataclasses import dataclass


@dataclass(frozen=True)
class Score:
    """Баллы студента за одну контрольную точку дисциплины."""

    group: str
    student: str
    discipline: str
    control: str
    max_points: float
    points: float

    def __post_init__(self):
        if self.max_points <= 0:
            raise ValueError("максимальный балл должен быть больше нуля")
        if not 0 <= self.points <= self.max_points:
            raise ValueError("балл должен быть от 0 до максимального")
