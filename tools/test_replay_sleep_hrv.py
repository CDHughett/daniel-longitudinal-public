"""Tests for the frozen-release overnight HRV example."""

from datetime import date
from decimal import Decimal
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import replay_sleep_hrv as baseline


class SleepReplayTests(unittest.TestCase):
    def test_uses_previous_calendar_day_and_does_not_fill_missing_hrv(self):
        data = b"date,hrv_ms\n2026-02-07,60\n2026-02-01,50\n2026-02-02,60\n2026-02-03,\n2026-02-04,78\n2026-02-06,80\n"
        result = baseline.replay(data)
        self.assertEqual((date(2026, 2, 2), date(2026, 2, 7)), result[:2])
        self.assertEqual((2, Decimal(15), Decimal(15), 1), result[2:])

    def test_rejects_duplicate_dates_and_invalid_values(self):
        for data in (
            b"date,hrv_ms\n2026-02-01,50\n2026-02-01,55\n",
            b"date,hrv_ms\n2026-02-01,NaN\n",
        ):
            with self.subTest(data=data), self.assertRaises(ValueError):
                baseline.replay(data)

    def test_rejects_csv_other_than_the_frozen_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "modified.csv"
            path.write_bytes(b"date,hrv_ms\n2026-02-01,50\n")
            with self.assertRaisesRegex(ValueError, "does not match"):
                baseline.read_frozen_csv(path)

    @unittest.skipUnless((baseline.ROOT / ".git").exists(), "export has no Git objects")
    def test_documented_command_on_frozen_git_object(self):
        result = subprocess.check_output(
            (sys.executable, "tools/replay_sleep_hrv.py"), cwd=baseline.ROOT, text=True
        )
        self.assertIn("Targets: 216 (2026-02-10 through 2026-09-13)\n", result)
        self.assertIn("Mean absolute error: 8.45 ms\n", result)
        self.assertIn("Median absolute error: 7.00 ms\n", result)
        self.assertIn("Absolute error within 10 ms (inclusive): 141/216\n", result)


if __name__ == "__main__":
    unittest.main()
