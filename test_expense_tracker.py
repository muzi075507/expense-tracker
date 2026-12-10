"""expense_tracker 的小测试（标准库 unittest）。"""

import os
import tempfile
import unittest
from datetime import date

from expense_tracker import add_expense, load, month_summary


class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "expenses.csv")

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_and_month_summary(self):
        add_expense(35, "餐饮", "午饭", date(2026, 12, 10), self.path)
        add_expense(15, "餐饮", "早饭", date(2026, 12, 10), self.path)
        add_expense(100, "日用", "", date(2026, 12, 11), self.path)
        add_expense(50, "餐饮", "", date(2026, 11, 20), self.path)
        s = month_summary(load(self.path), "2026-12")
        self.assertEqual(s["count"], 3)
        self.assertAlmostEqual(s["total"], 150.0)
        self.assertEqual(s["by_category"][0], ("日用", 100.0))
        self.assertEqual(s["by_category"][1], ("餐饮", 50.0))

    def test_empty_month(self):
        s = month_summary([], "2026-12")
        self.assertEqual(s["count"], 0)
        self.assertEqual(s["total"], 0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            add_expense(0, "餐饮", "", date(2026, 12, 10), self.path)
        with self.assertRaises(ValueError):
            add_expense(10, "  ", "", date(2026, 12, 10), self.path)
        with self.assertRaises(ValueError):
            month_summary([], "2026-13")


if __name__ == "__main__":
    unittest.main()
