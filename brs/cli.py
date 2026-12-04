import argparse

from . import __version__
from .models import Score
from .rating import debtors, discipline_stats, group_rating
from .storage import append_score, load_scores

DEFAULT_FILE = "data/scores.csv"


def build_parser():
    parser = argparse.ArgumentParser(
        prog="brs", description="Учёт и анализ балльно-рейтинговой системы студентов")
    parser.add_argument("--version", action="version", version="brs " + __version__)
    parser.add_argument("--file", default=DEFAULT_FILE, help="файл с баллами (CSV)")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="добавить баллы за контрольную точку")
    add.add_argument("--group", required=True)
    add.add_argument("--student", required=True)
    add.add_argument("--discipline", required=True)
    add.add_argument("--control", required=True, help="название контрольной точки")
    add.add_argument("--max", type=float, required=True, dest="max_points")
    add.add_argument("--points", type=float, required=True)

    rating = commands.add_parser("rating", help="рейтинг студентов группы")
    rating.add_argument("--group", required=True)
    rating.add_argument("--discipline")

    stats = commands.add_parser("stats", help="сводка по дисциплинам")
    stats.add_argument("--group")

    debt = commands.add_parser("debtors", help="студенты с процентом ниже порога")
    debt.add_argument("--threshold", type=float, default=50)
    return parser


def print_table(header, rows):
    table = [header] + [[str(cell) for cell in row] for row in rows]
    widths = [max(len(row[i]) for row in table) for i in range(len(header))]
    for row in table:
        print("  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip())


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.command == "add":
        try:
            score = Score(args.group, args.student, args.discipline, args.control,
                          args.max_points, args.points)
        except ValueError as error:
            print("Ошибка:", error)
            return 1
        append_score(args.file, score)
        print("Запись добавлена.")
        return 0

    scores = load_scores(args.file)
    if not scores:
        print("В файле", args.file, "нет записей.")
        return 1
    if args.command == "rating":
        rows = group_rating(scores, args.group, args.discipline)
        print_table(["Место", "Студент", "Процент", "Оценка"], rows)
    elif args.command == "stats":
        rows = [[s["discipline"], s["students"], s["average"], s["min"], s["max"],
                 s["success"], s["quality"]] for s in discipline_stats(scores, args.group)]
        print_table(["Дисциплина", "Студентов", "Средний", "Мин", "Макс",
                     "Успеваемость", "Качество"], rows)
    elif args.command == "debtors":
        rows = debtors(scores, args.threshold)
        print_table(["Группа", "Студент", "Дисциплина", "Процент"], rows)
    return 0
