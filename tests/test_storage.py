import contextlib
import io
import os
import tempfile
import unittest

from brs.cli import main
from brs.models import Score
from brs.storage import append_score, load_scores


class ScoreTest(unittest.TestCase):
    def test_points_above_maximum_are_rejected(self):
        with self.assertRaises(ValueError):
            Score("Г-1", "Иванов", "Физика", "точка", 30, 31)

    def test_negative_points_are_rejected(self):
        with self.assertRaises(ValueError):
            Score("Г-1", "Иванов", "Физика", "точка", 30, -1)

    def test_zero_maximum_is_rejected(self):
        with self.assertRaises(ValueError):
            Score("Г-1", "Иванов", "Физика", "точка", 0, 0)


class StorageTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "nested", "scores.csv")

    def tearDown(self):
        self.folder.cleanup()

    def run_add(self, points):
        with contextlib.redirect_stdout(io.StringIO()):
            return main(["--file", self.path, "add", "--group", "Г-1", "--student", "Иванов",
                         "--discipline", "Физика", "--control", "Экзамен", "--max", "40",
                         "--points", points])

    def test_missing_file_gives_empty_list(self):
        self.assertEqual(load_scores(self.path), [])

    def test_saved_records_are_read_back(self):
        first = Score("Г-1", "Иванов", "Физика", "Контрольная точка 1", 30, 27.5)
        second = Score("Г-1", "Петров, мл.", "Физика", "Экзамен", 40, 40)
        append_score(self.path, first)
        append_score(self.path, second)
        self.assertEqual(load_scores(self.path), [first, second])
        with open(self.path, encoding="utf-8") as f:
            self.assertEqual(f.read().count("group,student"), 1)

    def test_add_command_writes_record(self):
        code = self.run_add("35")
        self.assertEqual(code, 0)
        self.assertEqual(load_scores(self.path), [Score("Г-1", "Иванов", "Физика", "Экзамен", 40, 35)])

    def test_add_command_rejects_wrong_points(self):
        code = self.run_add("45")
        self.assertEqual(code, 1)
        self.assertEqual(load_scores(self.path), [])


if __name__ == "__main__":
    unittest.main()
