from collections import defaultdict

# Нижняя граница оценки в процентах от максимального балла.
GRADES = ((85, "отлично"), (70, "хорошо"), (50, "удовлетворительно"))
FAIL = "неудовлетворительно"
PASS_PERCENT = 50
QUALITY_PERCENT = 70


def grade(percent):
    """Оценка по проценту набранных баллов."""
    for bound, name in GRADES:
        if percent >= bound:
            return name
    return FAIL


def discipline_results(scores):
    """Процент набранных баллов для каждой тройки (группа, студент, дисциплина)."""
    got = defaultdict(float)
    top = defaultdict(float)
    for s in scores:
        key = (s.group, s.student, s.discipline)
        got[key] += s.points
        top[key] += s.max_points
    return {key: round(100 * got[key] / top[key], 1) for key in got}


def group_rating(scores, group, discipline=None):
    """Рейтинг группы: место, студент, средний процент по дисциплинам, оценка.

    Студенты с равным процентом делят одно место.
    """
    per_student = defaultdict(list)
    for (g, student, d), percent in discipline_results(scores).items():
        if g == group and discipline in (None, d):
            per_student[student].append(percent)
    rows = sorted(
        ((round(sum(v) / len(v), 1), student) for student, v in per_student.items()),
        key=lambda row: (-row[0], row[1]),
    )
    rating = []
    place, previous = 0, None
    for position, (percent, student) in enumerate(rows, 1):
        if percent != previous:
            place, previous = position, percent
        rating.append((place, student, percent, grade(percent)))
    return rating


def discipline_stats(scores, group=None):
    """Сводка по дисциплинам: число студентов, средний, наименьший и наибольший процент,
    успеваемость (доля набравших проходной процент) и качество (доля оценок «хорошо» и «отлично»).
    """
    per_discipline = defaultdict(list)
    for (g, _student, d), percent in discipline_results(scores).items():
        if group in (None, g):
            per_discipline[d].append(percent)
    stats = []
    for d in sorted(per_discipline):
        values = per_discipline[d]
        count = len(values)
        stats.append({
            "discipline": d,
            "students": count,
            "average": round(sum(values) / count, 1),
            "min": min(values),
            "max": max(values),
            "success": round(100 * sum(p >= PASS_PERCENT for p in values) / count, 1),
            "quality": round(100 * sum(p >= QUALITY_PERCENT for p in values) / count, 1),
        })
    return stats


def debtors(scores, threshold=PASS_PERCENT):
    """Студенты, у которых процент по дисциплине ниже порога."""
    return sorted(
        (g, student, d, percent)
        for (g, student, d), percent in discipline_results(scores).items()
        if percent < threshold
    )
