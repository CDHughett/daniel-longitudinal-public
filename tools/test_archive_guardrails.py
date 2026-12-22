"""Regression tests use disposable fixtures, never archived observations."""

from datetime import date
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import source_recoveries as recovery
import validate_append_only as append_only
import validate_coherence as coherence
from validate_repository_core import Report, Validator
from validate_weekly_rollover import validate as validate_rollover
from weekly_report_index import next_report_name, week_label


class AppendOnlyTests(unittest.TestCase):
    original = b"date,value\n2026-01-01,1\n2026-01-02,2\n"

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "-q")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "Fixture")
        self.git("config", "core.autocrlf", "false")
        for rel in append_only.PATHS:
            path = self.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(self.original)
        self.pre_ledger = self.commit()
        self.ledger = self.root / recovery.RECOVERIES
        self.ledger.write_bytes(recovery.HEADER_BYTES)
        self.base = self.commit()

    def git(self, *args):
        return subprocess.check_output(("git", *args), cwd=self.root).decode().strip()

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "Fixture", "--allow-empty")
        return self.git("rev-parse", "HEAD")

    def test_unchanged_or_appended(self):
        self.assertEqual([], append_only.validate(self.root, self.base, self.base))
        for rel in append_only.PATHS:
            (self.root / rel).write_bytes(self.original + b"2026-01-03,3\n")
        self.assertEqual([], append_only.validate(self.root, self.base, self.commit()))

    def test_each_file_protected_against_valid_row_edits(self):
        for rel in append_only.PATHS:
            (self.root / rel).write_bytes(self.original.replace(b",2\n", b",9\n"))
        errors = append_only.validate(self.root, self.base, self.commit())
        self.assertEqual(len(append_only.PATHS), len(errors))
        for rel, error in zip(append_only.PATHS, errors):
            self.assertIn(rel, error)
            self.assertIn("existing bytes changed", error)

    def test_truncation_and_reordering_fail(self):
        (self.root / append_only.PATHS[0]).write_bytes(b"date,value\n2026-01-01,1\n")
        (self.root / append_only.PATHS[1]).write_bytes(b"date,value\n2026-01-02,2\n2026-01-01,1\n")
        self.assertEqual(2, len(append_only.validate(self.root, self.base, self.commit())))

    def test_empty_or_missing_base_file_fails(self):
        (self.root / append_only.PATHS[0]).write_bytes(b"")
        (self.root / append_only.PATHS[1]).unlink()
        broken_base = self.commit()
        self.assertEqual(2, len(append_only.validate(self.root, broken_base, broken_base)))

    def test_empty_or_missing_candidate_file_fails(self):
        (self.root / append_only.PATHS[0]).write_bytes(b"")
        (self.root / append_only.PATHS[1]).unlink()
        self.assertEqual(2, len(append_only.validate(self.root, self.base, self.commit())))

    def test_bad_or_nonancestor_base_fails(self):
        candidate = self.commit()
        self.assertTrue(append_only.validate(self.root, "main", candidate))
        self.assertTrue(append_only.validate(self.root, "0" * 40, candidate))
        self.assertTrue(append_only.validate(self.root, candidate, self.base))


    def test_ledger_introduction_and_append_succeed(self):
        self.assertEqual([], append_only.validate(self.root, self.pre_ledger, self.base))
        self.ledger.write_bytes(recovery.HEADER_BYTES + b"synthetic append fixture\n")
        first_addendum = self.commit()
        self.assertEqual([], append_only.validate(self.root, self.base, first_addendum))
        self.ledger.write_bytes(recovery.HEADER_BYTES + b"changed fixture\n")
        self.assertTrue(append_only.validate(self.root, first_addendum, self.commit()))

    def test_ledger_missing_or_bootstrap_with_wrong_header_fails(self):
        self.ledger.unlink()
        self.assertTrue(append_only.validate(self.root, self.base, self.commit()))
        self.ledger.write_bytes(b"invalid header\n")
        self.assertTrue(append_only.validate(self.root, self.pre_ledger, self.commit()))


class SourceRecoveryTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.ledger = self.root / recovery.RECOVERIES
        self.ledger.parent.mkdir(parents=True)
        (self.root / recovery.MANIFEST).write_text(
            "source_version,coverage_start,coverage_end,size_bytes,sha256,hash_status\n"
            "v1.1,2026-02-16,2026-02-22,,,not_available_for_hash_registration\n"
            "v1.2,2026-02-23,2026-03-01,123," + "a" * 64 + ",registered\n",
            encoding="utf-8",
        )
        self.valid = "v1.1,2026-02-16,2026-02-22,2026-12-21,123," + "b" * 64 + ",retained_archive_chain\n"
        self.write_records("")

    def write_records(self, *records):
        self.ledger.write_bytes(recovery.HEADER_BYTES + "".join(records).encode("ascii"))

    def test_header_only_and_valid_later_registration(self):
        self.assertEqual([], recovery.validate(self.root))
        self.write_records(self.valid)
        self.assertEqual([], recovery.validate(self.root))

    def test_known_fingerprint_cannot_be_overridden(self):
        self.write_records(self.valid.replace(
            "v1.1,2026-02-16,2026-02-22", "v1.2,2026-02-23,2026-03-01"
        ))
        self.assertTrue(any("not an unregistered blank" in s for s in recovery.validate(self.root)))

    def test_rejects_duplicate_missing_version_and_changed_dates(self):
        self.write_records(self.valid, self.valid, self.valid.replace("v1.1", "v1.999"),
                           self.valid.replace("2026-02-16", "2026-02-15"))
        errors = recovery.validate(self.root)
        for message in ("duplicate recovered", "exactly one original", "coverage must match"):
            self.assertTrue(any(message in error for error in errors), errors)

    def test_rejects_bad_hash_size_date_and_evidence(self):
        self.write_records(self.valid.replace("2026-12-21,123,", "2026-02-01,0,")
                           .replace("b" * 64, "bad").replace("retained_archive_chain", "same_filename"))
        errors = recovery.validate(self.root)
        for message in ("cannot precede", "positive integer", "expected lowercase", "invalid verification"):
            self.assertTrue(any(message in error for error in errors), errors)


class WeekIndexTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "reports").mkdir()

    def report(self, label, status, start, end):
        (self.root / "reports" / f"{label}.md").write_text(
            f"**Status:** {status}\n**Observation window:** {start} through {end}\n"
            "**Weekly posture:** Fixture\n",
            encoding="utf-8",
        )

    def test_labels_across_new_year_and_53_monday_year(self):
        self.assertEqual("2026-W52", week_label(date(2026, 12, 28)))
        self.assertEqual("2027-W01", week_label(date(2027, 1, 4)))
        self.assertEqual("2027-W01.md", next_report_name("2026-W52.md"))
        self.assertEqual("2029-W53.md", next_report_name("2029-W52.md"))
        self.assertEqual("2030-W01.md", next_report_name("2029-W53.md"))
        with self.assertRaises(ValueError):
            next_report_name("2027-W00.md")

    def test_core_and_coherence_discover_cross_year_active_report(self):
        self.report("2026-W52", "Closed", "2026-12-28", "2027-01-03")
        self.report("2027-W01", "Active", "2027-01-04", "2027-01-10")
        report = Report()
        Validator(self.root, report).check_weekly_reports()
        self.assertEqual([], report.errors)
        self.assertEqual(["2027-W01.md"], report.metrics["active_weekly_reports"])
        with patch.object(coherence, "ROOT", self.root):
            errors = []
            self.assertEqual(("2027-W01", "2026-W52", "Fixture"), coherence.current_weekly_state(errors))
        self.assertEqual([], errors)

    def test_core_rejects_cross_year_gap_and_rollover_rejects_wrong_label(self):
        self.report("2026-W52", "Closed", "2026-12-28", "2027-01-03")
        self.report("2027-W02", "Active", "2027-01-04", "2027-01-10")
        report = Report()
        Validator(self.root, report).check_weekly_reports()
        self.assertTrue(any("Expected 2027-W01.md" in error.message for error in report.errors))
        # Other archive files are intentionally omitted; check the precise date/label error.
        self.assertTrue(any("must use internal label 2027-W01" in error for error in validate_rollover(self.root).errors))


if __name__ == "__main__":
    unittest.main()
