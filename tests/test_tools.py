"""Unit tests for the Student Productivity Toolkit."""

import tempfile
import unittest
from pathlib import Path

from grade_calculator import calculate_percentage, calculate_weighted_average
from study_planner import calculate_study_time
from task_tracker import add_task, list_tasks, mark_done, remove_task


class StudyPlannerTests(unittest.TestCase):
    def test_study_and_break_totals(self):
        self.assertEqual(
            calculate_study_time(3, 50, 10),
            {"study_minutes": 150, "break_minutes": 20, "total_minutes": 170},
        )

    def test_invalid_session_count(self):
        with self.assertRaises(ValueError):
            calculate_study_time(0, 50, 10)


class GradeCalculatorTests(unittest.TestCase):
    def test_percentage(self):
        self.assertAlmostEqual(calculate_percentage(420, 500), 84.0)

    def test_rejects_marks_above_total(self):
        with self.assertRaises(ValueError):
            calculate_percentage(510, 500)

    def test_weighted_average(self):
        self.assertAlmostEqual(
            calculate_weighted_average([80, 90], [40, 60]), 86.0
        )


class TaskTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "tasks.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_list_complete_and_remove(self):
        task = add_task("Revise algebra", self.data_file)
        self.assertEqual(task["id"], 1)
        self.assertEqual(len(list_tasks(self.data_file)), 1)
        self.assertTrue(mark_done(1, self.data_file))
        self.assertTrue(list_tasks(self.data_file)[0]["done"])
        self.assertTrue(remove_task(1, self.data_file))
        self.assertEqual(list_tasks(self.data_file), [])

    def test_rejects_empty_description(self):
        with self.assertRaises(ValueError):
            add_task("   ", self.data_file)


if __name__ == "__main__":
    unittest.main()
