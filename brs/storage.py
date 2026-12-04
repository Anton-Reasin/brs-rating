import csv
import os

from .models import Score

FIELDS = ["group", "student", "discipline", "control", "max_points", "points"]


def load_scores(path):
    """Читает все записи из файла CSV. Если файла нет, возвращает пустой список."""
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return [
            Score(r["group"], r["student"], r["discipline"], r["control"],
                  float(r["max_points"]), float(r["points"]))
            for r in csv.DictReader(f)
        ]


def append_score(path, score):
    """Дописывает запись в конец файла. Заголовок ставится только в новый файл."""
    is_new = not os.path.exists(path) or os.path.getsize(path) == 0
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(FIELDS)
        writer.writerow([score.group, score.student, score.discipline, score.control,
                         _number(score.max_points), _number(score.points)])


def _number(value):
    return int(value) if float(value).is_integer() else value
