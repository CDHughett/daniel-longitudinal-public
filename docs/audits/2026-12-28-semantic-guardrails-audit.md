# Post-W51 rollover semantic guardrails audit

**Checked:** 2026-12-28
**Baseline:** `7bdaec93564e48dab75adfdac7fdf819d307a2ee` (W51/W52 integrated rollover)

The rollover was reviewed from source/reproducer, statistical, lifecycle, skeptical-reader and privacy perspectives. The current checks reconcile 322 daily and sleep dates, 526 completed-session IDs, 67 bounded context events and 46 unique private-source versions. The frozen overnight-HRV replay remains a historical exercise, with 216 targets, MAE 8.45 ms, median 7.00 ms and 141/216 errors within 10 ms. The original October 19 evaluation-plan file is identical to the live plan. This is an audit of record integrity and interpretation boundaries, not independent experimental validation.

Concrete failure modes demonstrated in disposable fixtures:

| Risk | Earlier behavior | Hardened behavior |
|---|---|---|
| Numeric contamination | A nonnegative float check could allow NaN or infinity; canonical sleep values could be silently truncated or skipped. | Nonblank numeric fields checked for finite/nonnegative values; minute/count fields must be whole numbers. |
| Plausible but wrong provenance | Canonical syntax alone could pass a nonexistent version, wrong extraction target or incorrect locator date. | Unique manifest resolution, source kind, declared target, coverage, and exact daily/training date and sheet required. Context may legitimately cite an earlier baseline. |
| Missing weekly evidence | A wholly blank series could skip comparison against a populated report; partial means and distance lacked an observed-count gate. | Zero observations require `NA`; partial denominators are explicit; missing/non-scalar completed duration fails. No blank treated as a zero distance. |
| Accidentally public workbook | The extracted package screened spreadsheet/private workbook filenames only after main integration. | The core validator now screens the known extensions and retained filename convention locally and in required PR validation. The package screen is retained independently. |
| Reader trust | The original prediction link pointed at mutable main. | Pin the original criteria link to the exact October 19 commit. |

No historical rows, source fingerprints, prediction scores, phase declaration or release identity were changed. A registered private fingerprint verifies identity when the original is available to compare; it does not prove an outsider can access it. Filename screening does not detect arbitrary renamed documents, certify privacy, or undo an accidental public upload. The retained legacy source-quality warnings and unsupported causal claims remain outside what automated verification can settle.
