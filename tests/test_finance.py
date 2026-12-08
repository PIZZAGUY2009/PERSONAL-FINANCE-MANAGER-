import tempfile
import unittest
from pathlib import Path
from finance import (
    add_transaction,
    empty_transactions,
    load_transactions,
    save_transactions,
    monthly_summary,
    generate_insights,
)


class FinanceTests(unittest.TestCase):
    def test_add_transaction(self):
        df = add_transaction(empty_transactions(), "2026-12-01", "Expense", "Food", 120, "Lunch")
        self.assertEqual(len(df), 1)
        self.assertEqual(df.iloc[0]["amount"], 120)

    def test_reject_invalid_amount(self):
        with self.assertRaises(ValueError):
            add_transaction(empty_transactions(), "2026-12-01", "Expense", "Food", 0)

    def test_monthly_summary(self):
        df = empty_transactions()
        df = add_transaction(df, "2026-12-01", "Income", "Allowance", 1000)
        df = add_transaction(df, "2026-12-02", "Expense", "Food", 250)
        self.assertEqual(
            monthly_summary(df, 2026, 12),
            {"income": 1000.0, "expenses": 250.0, "balance": 750.0},
        )

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data" / "transactions.csv"
            df = add_transaction(empty_transactions(), "2026-12-01", "Expense", "Food", 80)
            save_transactions(df, path)
            loaded = load_transactions(path)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(float(loaded.iloc[0]["amount"]), 80)

    def test_insight_generated(self):
        df = add_transaction(empty_transactions(), "2026-12-01", "Income", "Allowance", 1000)
        df = add_transaction(df, "2026-12-02", "Expense", "Food", 100)
        insights = generate_insights(df, 2026, 12)
        self.assertTrue(any("savings rate" in item.lower() for item in insights))


if __name__ == "__main__":
    unittest.main()
