"""Shared report discovery and calendar-boundary rules."""

import re
from datetime import date, timedelta
from pathlib import Path

REPORT_NAME = re.compile(r"^(\d{4})-W(\d{2})\.md$")
CALENDAR_RULE_START = date(2026, 12, 28)


def weekly_reports(directory: Path) -> list[Path]:
    """Fixed-width names sort by reporting year, then by week."""
    return sorted(path for path in directory.glob("*.md") if REPORT_NAME.fullmatch(path.name))


def week_label(monday: date) -> str:
    """Count from the first Monday of the Monday's Gregorian year."""
    if monday.weekday() != 0:
        raise ValueError(f"{monday} is not a Monday")
    january_1 = date(monday.year, 1, 1)
    first_monday = january_1 + timedelta(days=(-january_1.weekday()) % 7)
    return f"{monday.year:04d}-W{1 + (monday - first_monday).days // 7:02d}"


def next_report_name(name: str) -> str:
    """Advance one label, including a year with 53 Monday-start weeks."""
    year, week = (int(part) for part in REPORT_NAME.fullmatch(name).groups())
    last_day = date(year, 12, 31)
    last_monday = last_day - timedelta(days=last_day.weekday())
    last_week = int(week_label(last_monday)[-2:])
    if not 1 <= week <= last_week:
        raise ValueError(f"{name} is outside the reporting year's week range")
    if week == last_week:
        return f"{year + 1:04d}-W01.md"
    return f"{year:04d}-W{week + 1:02d}.md"
