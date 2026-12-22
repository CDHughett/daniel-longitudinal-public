#!/usr/bin/env python3
"""Replay a previous-day overnight HRV baseline on the frozen v1.1.0 CSV."""

import argparse
import csv
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
import hashlib
import io
from pathlib import Path
from statistics import mean, median
import subprocess
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
FROZEN_COMMIT = "92126e1cc882c3822d9e03b30b11cfc1d30b4fbb"
CSV_PATH = "data/sleep_longitudinal_v1.csv"
FROZEN_CSV_SHA256 = "227fdd8b2198714ce46ab7544b992f886643715763f38397b31dcdf0ffcfa72d"


class Replay(NamedTuple):
    first_target: date
    last_target: date
    count: int
    mae_ms: Decimal
    median_ae_ms: Decimal
    within_10_ms: int


def read_frozen_csv(path: Path | None = None) -> bytes:
    if path is None:
        try:
            data = subprocess.check_output(
                ("git", "show", f"{FROZEN_COMMIT}:{CSV_PATH}"),
                cwd=ROOT,
                stderr=subprocess.DEVNULL,
            )
        except (OSError, subprocess.CalledProcessError) as exc:
            raise ValueError(
                "Cannot read the frozen release from Git. Fetch the v1.1.0 tag in a Git clone, "
                "or use --csv with the original CSV extracted from the v1.1.0 release ZIP."
            ) from exc
    else:
        data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != FROZEN_CSV_SHA256:
        raise ValueError(
            "CSV does not match the frozen v1.1.0 file. "
            "Use the exact release bytes, not the live CSV or a re-saved copy."
        )
    return data


def replay(data: bytes) -> Replay:
    rows = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    if not {"date", "hrv_ms"}.issubset(rows.fieldnames or []):
        raise ValueError("Expected date and hrv_ms columns.")
    values: dict[date, Decimal | None] = {}
    for i, row in enumerate(rows, 2):
        raw_date = row.get("date")
        raw_hrv = row.get("hrv_ms")
        if raw_date is None or raw_hrv is None:
            raise ValueError(f"Missing date or HRV column at CSV row {i}.")
        try:
            wake_date = date.fromisoformat(raw_date)
            hrv = Decimal(raw_hrv) if raw_hrv.strip() else None
        except (ValueError, InvalidOperation) as exc:
            raise ValueError(f"Invalid date or HRV at CSV row {i}.") from exc
        if wake_date in values:
            raise ValueError(f"Duplicate wake date: {wake_date}.")
        if hrv is not None and (not hrv.is_finite() or hrv <= 0):
            raise ValueError(f"Invalid HRV at CSV row {i}.")
        values[wake_date] = hrv

    targets: list[date] = []
    errors: list[Decimal] = []
    for wake_date, actual in sorted(values.items()):
        previous = values.get(wake_date - timedelta(days=1))
        if previous is not None and actual is not None:
            targets.append(wake_date)
            errors.append(abs(actual - previous))

    if not errors:
        raise ValueError("No adjacent wake-date pairs with both HRV values available.")
    return Replay(
        targets[0], targets[-1], len(errors),
        mean(errors), median(errors), sum(err <= 10 for err in errors),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="exact canonical sleep CSV extracted from v1.1.0")
    args = parser.parse_args()
    try:
        result = replay(read_frozen_csv(args.csv))
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"Error: {exc}\n")
    print("Historical replay: previous-day overnight HRV (v1.1.0)")
    print(f"Targets: {result.count} ({result.first_target} through {result.last_target})")
    print(f"Mean absolute error: {result.mae_ms:.2f} ms")
    print(f"Median absolute error: {result.median_ae_ms:.2f} ms")
    print(f"Absolute error within 10 ms (inclusive): {result.within_10_ms}/{result.count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
