"""Validate dated file-identity addenda without mutating the original manifest."""

import csv
import re
from datetime import date
from pathlib import Path

MANIFEST = "data/source_provenance/daniel_dataset_private_manifest.csv"
RECOVERIES = "data/source_provenance/daniel_dataset_source_recoveries.csv"
HEADER = (
    "source_version", "coverage_start", "coverage_end", "registered_on",
    "size_bytes", "sha256", "verification_basis",
)
HEADER_BYTES = (",".join(HEADER) + "\n").encode("ascii")
MISSING_AT_REGISTRATION = "not_available_for_hash_registration"
VERIFICATION_BASES = {"retained_archive_chain", "contemporaneous_identity_record"}


def iso_date(value: str) -> date:
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError("expected YYYY-MM-DD")
    return parsed


def validate(root: Path) -> list[str]:
    errors = []
    try:
        with (root / MANIFEST).open(encoding="utf-8-sig", newline="") as handle:
            manifest = list(csv.DictReader(handle, strict=True))
        with (root / RECOVERIES).open(encoding="utf-8", newline="") as handle:
            reader = csv.reader(handle, strict=True)
            if next(reader, []) != list(HEADER):
                return [f"{RECOVERIES}: invalid header"]
            recoveries = list(reader)
    except (OSError, UnicodeError, csv.Error):
        return [f"{RECOVERIES}: could not read ledger or original manifest"]

    by_version = {}
    for entry in manifest:
        by_version.setdefault(entry.get("source_version"), []).append(entry)
    seen = set()
    for line, row in enumerate(recoveries, 2):
        location = f"{RECOVERIES}: record {line}"
        if len(row) != len(HEADER):
            errors.append(f"{location}: incorrect field count")
            continue
        version, start, end, registered_on, size, sha256, basis = row
        if version in seen:
            errors.append(f"{location}: duplicate recovered source version")
        seen.add(version)
        entries = by_version.get(version, [])
        if len(entries) != 1:
            errors.append(f"{location}: requires exactly one original manifest record")
        else:
            original = entries[0]
            if original.get("hash_status") != MISSING_AT_REGISTRATION or any(
                original.get(key) != "" for key in ("sha256", "size_bytes")
            ):
                errors.append(f"{location}: original fingerprint is not an unregistered blank")
            if (start, end) != (original.get("coverage_start"), original.get("coverage_end")):
                errors.append(f"{location}: coverage must match the original manifest record")
        try:
            if not iso_date(start) <= iso_date(end) <= iso_date(registered_on):
                errors.append(f"{location}: recovery date cannot precede source coverage")
        except ValueError:
            errors.append(f"{location}: invalid ISO date")
        if not re.fullmatch(r"[1-9][0-9]*", size):
            errors.append(f"{location}: size must be a positive integer in bytes")
        if not re.fullmatch(r"[0-9a-f]{64}", sha256):
            errors.append(f"{location}: expected lowercase SHA-256")
        if basis not in VERIFICATION_BASES:
            errors.append(f"{location}: invalid verification basis")
    return errors
