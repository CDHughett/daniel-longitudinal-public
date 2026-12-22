#!/usr/bin/env python3
"""Compare committed bytes of governed append-only CSVs across two commits."""

import argparse
import re
import subprocess
from pathlib import Path

from source_recoveries import HEADER_BYTES, RECOVERIES

PATHS = (
    "data/daily_biomarkers_v1.csv",
    "data/sleep_longitudinal_v1.csv",
    "data/training_blocks_v1.csv",
    "data/context_events_v1.csv",
    "data/source_provenance/daniel_dataset_private_manifest.csv",
)
ROOT = Path(__file__).resolve().parents[1]
FULL_OID = re.compile(r"[0-9a-f]{40}")


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(("git", *args), cwd=root, stderr=subprocess.PIPE)


def protected_bytes(root: Path, commit: str, path: str) -> bytes:
    entry = git(root, "ls-tree", commit, "--", path).split()
    if len(entry) != 4 or entry[0] != b"100644" or entry[1] != b"blob":
        raise ValueError(f"{commit[:12]}: missing or not a regular CSV")
    data = git(root, "cat-file", "blob", entry[2].decode("ascii"))
    if not data or not data.endswith(b"\n"):
        raise ValueError(f"{commit[:12]}: empty CSV or missing final newline")
    return data


def validate(root: Path, base: str, candidate: str) -> list[str]:
    for label, oid in (("base", base), ("candidate", candidate)):
        if not FULL_OID.fullmatch(oid):
            return [f"{label}: expected a full 40-digit commit ID"]
        try:
            if git(root, "cat-file", "-t", oid).strip() != b"commit":
                return [f"{label}: not a commit"]
        except subprocess.CalledProcessError:
            return [f"{label}: commit object is unavailable"]
    try:
        git(root, "merge-base", "--is-ancestor", base, candidate)
    except subprocess.CalledProcessError:
        return ["candidate does not descend from the supplied base commit"]

    errors = []
    for path in (*PATHS, RECOVERIES):
        try:
            # Only the new ledger can be absent before it was introduced.
            # It still requires the canonical header and full schema validation.
            if path == RECOVERIES and not git(root, "ls-tree", base, "--", path):
                previous = HEADER_BYTES
            else:
                previous = protected_bytes(root, base, path)
            current = protected_bytes(root, candidate, path)
            if not current.startswith(previous):
                errors.append(f"{path}: existing bytes changed, were reordered, or were removed")
        except ValueError as exc:
            errors.append(f"{path}: {exc}")
        except subprocess.CalledProcessError:
            errors.append(f"{path}: could not read committed bytes")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", help="full base commit ID")
    parser.add_argument("candidate", help="full candidate commit ID (PR merge result in CI)")
    args = parser.parse_args()
    errors = validate(ROOT, args.base, args.candidate)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"PASS: append-only history preserved in all {len(PATHS) + 1} governed CSVs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
