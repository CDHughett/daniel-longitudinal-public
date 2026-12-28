"""Regression fixtures for semantic provenance, missingness and privacy checks."""
from datetime import date, timedelta
from pathlib import Path
import csv
import tempfile
import unittest

import validate_machine_readable as machine
import validate_weekly_rollover as weekly
from validate_repository_core import Report, Validator


class NumericAndLocatorTests(unittest.TestCase):
    def setUp(self):
        targets = "daily_biomarkers_v1.csv;training_blocks_v1.csv;context_events_v1.csv"
        self.rows = [
            dict(source_version="v1.0", source_kind="private_pdf_snapshot",
                 coverage_start="2026-02-09", coverage_end="2026-02-15",
                 public_extraction_targets=targets),
            dict(source_version="v1.45", source_kind="private_workbook",
                 coverage_start="2026-12-21", coverage_end="2026-12-27",
                 public_extraction_targets=targets),
        ]
        self.result = machine.Results()
        self.index = machine.manifest_index(self.rows, self.result)
        self.assertEqual([], self.result.errors)

    def check_ref(self, ref, target, row_date=None):
        result = machine.Results()
        machine.validate_source_ref(ref, "fixture", result, manifest=self.index,
                                    target=target, row_date=row_date)
        return result.errors

    def test_nonfinite_numeric_values_rejected_blanks_preserved(self):
        for value in ("nan", "inf", "-inf", "1e999", "-0.1", "not a number"):
            with self.subTest(value=value):
                result = machine.Results()
                machine.validate_float(value, "fixture", result)
                self.assertTrue(result.errors)
        for value in ("", "0", "74.2"):
            result = machine.Results()
            machine.validate_float(value, "fixture", result)
            self.assertEqual([], result.errors)

    def test_legacy_unhashed_pdf_and_modern_workbook_valid(self):
        self.assertEqual([], self.check_ref(
            "private_pdf:Daniel_Dataset_v1.0:Daily Biomarkers:2026-02-09",
            machine.DAILY_PATH, "2026-02-09"))
        self.assertEqual([], self.check_ref(
            "private_workbook:Daniel_Dataset_v1.45:Training Blocks:2026-12-21:B1",
            machine.TRAINING_PATH, "2026-12-21"))
        # A context event may cite a preceding baseline inside the source coverage.
        self.assertEqual([], self.check_ref(
            "private_workbook:Daniel_Dataset_v1.45:Sleep Log:2026-12-21",
            machine.EVENTS_PATH))

    def test_syntax_valid_refs_with_wrong_version_kind_date_sheet_or_target_fail(self):
        base = "private_workbook:Daniel_Dataset_v1.45:Training Blocks:2026-12-21:B1"
        for ref in (base.replace("v1.45", "v9.99"),
                    base.replace("2026-12-21", "2026-12-28"),
                    base.replace("2026-12-21", "2026-12-22"),
                    base.replace("2026-12-21", "2026-02-30"),
                    base.replace("private_workbook", "private_pdf"),
                    base.replace("Training Blocks", "Daily Biomarkers")):
            with self.subTest(ref=ref):
                self.assertTrue(self.check_ref(ref, machine.TRAINING_PATH, "2026-12-21"))
        self.index["v1.45"] = dict(self.index["v1.45"], public_extraction_targets="context_events_v1.csv")
        self.assertTrue(any("extraction target" in err for err in self.check_ref(
            base, machine.TRAINING_PATH, "2026-12-21")))

    def test_duplicate_source_version_fails(self):
        result = machine.Results()
        machine.manifest_index(self.rows + self.rows[:1], result)
        self.assertTrue(any("duplicate source version" in err for err in result.errors))


class CloseoutMissingnessTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        reports = self.root / "reports"
        reports.mkdir()
        self.closed = reports / "2026-W52.md"
        (reports / "2027-W01.md").write_text(
            "**Status:** Active\n**Observation window:** 2027-01-04 through 2027-01-10\n",
            encoding="utf-8")
        self.daily = []
        self.sleep = []
        self.training = []
        for i in range(7):
            day = (date(2026, 12, 28) + timedelta(days=i)).isoformat()
            self.daily.append(dict(date=day, morning_weight_lb="200", daily_hrv_ms="50",
                                   resting_hr_bpm="45", daily_avg_hr_bpm="60"))
            self.sleep.append(dict(date=day, hrv_ms="55", sleep_hr_avg_bpm="47",
                                   total_sleep_min="480", deep_sleep_min="90", rem_sleep_min="60"))
            self.training.append(dict(date=day, block_type="b1", session_id=f"{day}-B1",
                                      duration_min="55", distance_mi="3.02"))
        self.write_csv(weekly.MANIFEST_PATH, [dict(coverage_start="2026-12-28",
                                                 coverage_end="2027-01-03", hash_status="registered",
                                                 source_version="v1.46")])

    def write_csv(self, relative, rows):
        p = self.root / relative
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)

    def run_fixture(self, hrv="50.0 ms", hrv_notes="", b1_notes="385 formal minutes / 21.14 miles"):
        self.write_csv(weekly.DAILY_PATH, self.daily)
        self.write_csv(weekly.SLEEP_PATH, self.sleep)
        self.write_csv(weekly.TRAINING_PATH, self.training)
        values = {
            "Morning bodyweight": ("200.0 lb", ""),
            "Daily biomarker HRV": (hrv, hrv_notes),
            "Resting heart rate": ("45.0 bpm", ""),
            "Daily average heart rate": ("60.0 bpm", ""),
            "Sleep HRV": ("55.0 ms", ""),
            "Sleep average heart rate": ("47.0 bpm", ""),
            "Total sleep": ("8h00m", ""),
            "Deep sleep": ("1h30m", ""),
            "REM sleep": ("1h00m", ""),
            "B1 sessions": ("7", b1_notes),
            "Load Integration sessions": ("0", "0 formal minutes"),
            "Total formal training": ("385 min", "7 completed sessions"),
        }
        self.closed.write_text(
            "**Status:** Closed\n**Observation window:** 2026-12-28 through 2027-01-03\n"
            "## Structured Weekly Metrics\n"
            "| Metric | Value | Source | Notes |\n|---|---|---|---|\n" +
            "".join(f"| {label} | {value} | fixture | {note} |\n"
                    for label, (value, note) in values.items()), encoding="utf-8")
        return weekly.validate(self.root)

    def test_complete_cross_year_fixture_passes(self):
        self.assertEqual([], self.run_fixture().errors)

    def test_all_missing_cannot_pass_numeric_report_and_na_is_valid(self):
        for row in self.daily:
            row["daily_hrv_ms"] = ""
        self.assertTrue(any("Daily biomarker HRV mismatch" in err for err in self.run_fixture().errors))
        self.assertEqual([], self.run_fixture(hrv="NA").errors)

    def test_partial_average_requires_observed_count(self):
        for row in self.daily[:2]:
            row["daily_hrv_ms"] = ""
        self.assertTrue(any("5/7 observed" in err for err in self.run_fixture().errors))
        self.assertEqual([], self.run_fixture(hrv_notes="5/7 observed").errors)

    def test_partial_distance_requires_observed_count(self):
        self.training[0]["distance_mi"] = ""
        self.assertTrue(any("6/7 observed" in err for err in
                            self.run_fixture(b1_notes="385 formal minutes / 18.12 miles").errors))
        self.assertEqual([], self.run_fixture(
            b1_notes="385 formal minutes / 18.12 miles; 6/7 observed").errors)

    def test_missing_distance_is_not_zero_miles(self):
        for row in self.training:
            row["distance_mi"] = ""
        self.assertTrue(any("distance NA" in err for err in
                            self.run_fixture(b1_notes="385 formal minutes / 0.00 miles").errors))
        self.assertEqual([], self.run_fixture(b1_notes="385 formal minutes / distance NA").errors)

    def test_invalid_duration_and_numeric_values_fail_without_crashing(self):
        self.training[0]["duration_min"] = "nan"
        self.daily[0]["daily_hrv_ms"] = "inf"
        errors = self.run_fixture().errors
        self.assertTrue(any("duration" in err for err in errors))
        self.assertTrue(any("finite" in err for err in errors))


class PrivacyAndSleepTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_private_filename_screens_and_public_provenance_is_allowed(self):
        (self.root / "daniel_dataset_private_manifest.csv").write_text("fixture")
        report = Report()
        Validator(self.root, report).check_private_artifact_names()
        self.assertEqual([], report.errors)
        for name in ("renamed.XLSX", "Daniel_Dataset_v9.99.pdf"):
            (self.root / name).write_text("synthetic fixture")
        report = Report()
        Validator(self.root, report).check_private_artifact_names()
        self.assertEqual(2, len(report.errors))

    def test_sleep_nonfinite_and_fractional_integer_rejected(self):
        p = self.root / "data" / "sleep_longitudinal_v1.csv"
        p.parent.mkdir()
        p.write_text("date,total_sleep_min,deep_sleep_min,light_sleep_min,rem_sleep_min,hrv_ms,awake_min\n"
                     "2026-12-28,480,90,330,60,NaN,3.5\n", encoding="utf-8")
        report = Report()
        Validator(self.root, report).check_canonical_sleep()
        self.assertTrue(any("hrv_ms" in error.message for error in report.errors))
        self.assertTrue(any("awake_min" in error.message for error in report.errors))


if __name__ == "__main__":
    unittest.main()
