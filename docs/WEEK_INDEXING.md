# Week Indexing Convention

This repository uses an internal week indexing system for reports and active dashboard updates.

## Key Rule

Report labels such as `2026-W17` represent internal reporting weeks, not strict ISO calendar weeks.

## Offset

The internal reporting week may be offset from the calendar week depending on reporting cadence.

Example:

- Internal reporting label: `2026-W17`
- Calendar week: `2026-W18`

## Year Boundaries

Starting with the December 28, 2026 window, study weeks run Monday through Sunday. The Monday determines the reporting year. The first Monday in January begins `W01`; the last week of the previous year therefore includes any January days before that Monday. There is no `W00`, and a year with 53 Mondays can have a `W53`. Earlier report labels remain as published.

| Observation window (inclusive) | Internal study label | ISO calendar label |
| --- | --- | --- |
| Dec 21–27, 2026 | `2026-W51` | `2026-W52` |
| Dec 28, 2026–Jan 3, 2027 | `2026-W52` | `2026-W53` |
| Jan 4–10, 2027 | `2027-W01` | `2027-W01` |

Private narrative sequence numbers and device week labels are separate. Match records by their actual dates, not by identical-looking week labels.

## Why This Exists

The reporting system is structured around:

- Complete data windows
- Retrospective weekly closeouts
- Consistent reporting cadence
- Snapshot and artifact alignment

This makes the archive easier to interpret longitudinally than strict calendar-week labeling alone.

## Interpretation Guidance

Week references in:

- `LATEST.md`
- `/reports`
- `CHANGELOG.md`

should be interpreted as internal reporting windows unless otherwise stated.

## Integrity Note

This is a naming convention only.

No data is shifted, omitted, or misaligned due to this offset.
