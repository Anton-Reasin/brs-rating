import unittest

from brs.models import Score
from brs.rating import debtors, discipline_results, discipline_stats, grade, group_rating


def score(student, discipline, max_points, points, group="Г-1"):
    return Score(group, student, discipline, "точка", max_points, points)


class GradeTest(unittest.TestCase):
    def test_bounds(self):
        self.assertEqual(grade(100), "отлично")
        self.assertEqual(grade(85), "отлично")
        self.assertEqual(grade(84.9), "хорошо")
        self.assertEqual(grade(70), "хорошо")
        self.assertEqual(grade(69.9), "удовлетворительно")
        self.assertEqual(grade(50), "удовлетворительно")
        self.assertEqual(grade(49.9), "неудовлетворительно")
        self.assertEqual(grade(0), "неудовлетворительно")


class RatingTest(unittest.TestCase):
    def setUp(self):
        self.scores = [
            score("Иванов", "Физика", 40, 30), score("Иванов", "Физика", 60, 50),
            score("Иванов", "Химия", 100, 60),
            score("Петров", "Физика", 100, 80), score("Петров", "Химия", 100, 60),
            score("Сидоров", "Физика", 100, 40), score("Сидоров", "Химия", 100, 45),
            score("Орлов", "Физика", 100, 90, group="Г-2"),
        ]

    def test_points_of_one_discipline_are_summed(self):
        results = discipline_results(self.scores)
        self.assertEqual(results[("Г-1", "Иванов", "Физика")], 80.0)
        self.assertEqual(results[("Г-1", "Сидоров", "Химия")], 45.0)

    def test_percent_does_not_depend_on_scale(self):
        results = discipline_results([score("Иванов", "Физика", 20, 15)])
        self.assertEqual(results[("Г-1", "Иванов", "Физика")], 75.0)

    def test_group_rating_order_and_shared_place(self):
        rating = group_rating(self.scores, "Г-1")
        self.assertEqual(rating, [
            (1, "Иванов", 70.0, "хорошо"),
            (1, "Петров", 70.0, "хорошо"),
            (3, "Сидоров", 42.5, "неудовлетворительно"),
        ])

    def test_group_rating_by_discipline(self):
        rating = group_rating(self.scores, "Г-1", "Химия")
        self.assertEqual([row[1] for row in rating], ["Иванов", "Петров", "Сидоров"])
        self.assertEqual([row[0] for row in rating], [1, 1, 3])

    def test_other_group_is_not_mixed_in(self):
        self.assertEqual(group_rating(self.scores, "Г-2"), [(1, "Орлов", 90.0, "отлично")])

    def test_unknown_group_gives_empty_rating(self):
        self.assertEqual(group_rating(self.scores, "Г-9"), [])

    def test_discipline_stats(self):
        stats = {s["discipline"]: s for s in discipline_stats(self.scores, "Г-1")}
        physics = stats["Физика"]
        self.assertEqual(physics["students"], 3)
        self.assertEqual(physics["average"], 66.7)
        self.assertEqual((physics["min"], physics["max"]), (40.0, 80.0))
        self.assertEqual(physics["success"], 66.7)
        self.assertEqual(physics["quality"], 66.7)
        self.assertEqual(stats["Химия"]["quality"], 0.0)

    def test_debtors(self):
        self.assertEqual(debtors(self.scores), [
            ("Г-1", "Сидоров", "Физика", 40.0),
            ("Г-1", "Сидоров", "Химия", 45.0),
        ])
        self.assertEqual(len(debtors(self.scores, threshold=61)), 4)


if __name__ == "__main__":
    unittest.main()
