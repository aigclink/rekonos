import unittest
from decimal import Decimal
from io import StringIO
from pathlib import Path
from cost import calculate

HEADER = "task,attempt,status,extra_usage,review_minutes\n"


def sample(rows, fixed="0", hourly="60"):
    return calculate(StringIO(HEADER + rows), fixed, hourly)


class UnitCostTest(unittest.TestCase):
    def test_meetings(self):
        with (Path(__file__).parent / "examples/meetings.csv").open() as f:
            r = calculate(f, "16", "80")
        self.assertEqual((r["tasks"], r["attempts"], r["accepted"]), (10, 12, 8))
        self.assertEqual((r["extra_usage"], r["fixed"], r["review"]), (24, 16, 80))
        self.assertEqual((r["total"], r["per_accepted"]), (120, 15))

    def test_reopened_work(self):
        r = sample("a,2,pending,1,2\na,1,accepted,3,4\n")
        self.assertEqual(r["total"], 10)
        self.assertIsNone(r["per_accepted"])

    def test_one_delivery_many_revisions(self):
        r = sample("a,1,accepted,0.1,0\na,2,accepted,0.2,0\n")
        self.assertEqual(r["per_accepted"], Decimal("0.3"))

    def test_no_double_import(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            sample("a,1,rejected,1,2\na,1,accepted,1,2\n")

    def test_missing_or_invalid_data(self):
        for row in ["a,1,accepted,,2", "a,1,pending,-3,1", "a,0,accepted,1,2",
                    "a,1,done,1,2", "a,1,rejected,NaN,1", "a,1,accepted,1", ""]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                sample(row)

    def test_fixed_fee_once(self):
        r = sample("a,1,accepted,0,0\nb,1,accepted,0,0\n", fixed="11")
        self.assertEqual(r["per_accepted"], Decimal("5.5"))


if __name__ == "__main__":
    unittest.main()
