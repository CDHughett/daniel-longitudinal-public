# W49/W50 rollover integrity audit

**Checked:** 2026-12-14 UTC
**Production baseline:** `af5e204e2f00dcdd91264b052b8c462c69ecee5d`
**Scope:** source reconciliation and archive consistency; not independent verification of the participant's training, wearable estimates, physiological outcomes or causal effects.

The exact retained 379,436-byte `Daniel_Dataset_v1.43` has SHA-256 `6941f2c9e4eb0671ae162d2911887ae7c035f3fdda123a86cf7399b73b3428c9`. Weekly Summary was populated. A second pass matched the ordered December 7–13 workbook rows to the public extract: 35/35 daily quantitative fields, 49/49 structured sleep fields, seven sleep-stage distributions, and all 13 completed training durations, intensity/range/effort/context fields checked against their respective source columns. Source-note awake minutes and efficiency are estimates; the training HR ranges are prescribed or reported, not independent session measures. Scheduled Dec 11 LI rest is excluded. The private workbook, operator narrative and raw device material remain unpublished.

| Public CSV | Baseline rows | Added | Result | Historical prefix |
|---|---:|---:|---:|---|
| Daily biomarkers | 301 | 7 | 308 | Byte exact |
| Canonical sleep | 301 | 7 | 308 | Byte exact |
| Training | 487 | 13 | 500 | Byte exact |
| Context events | 64 | 1 | 65 | Byte exact |
| Retained-source manifest | 43 | 1 | 44 | Byte exact |

The [W49 closeout](../../reports/2026-W49.md) keeps its opening text and changes its standardized status header before adding retrospective findings. B1/LI reconcile to 400/325 minutes, with 15 running minutes already inside B1; total 725 minutes. [W50](../../reports/2026-W50.md) is outcome-free. The previously defined comparison windows remain separate from the active report; the separately received nine-file Dec 6–12 capture was visually reconciled and checksum-registered without publishing source images or filling missing X figures. The kickoff, source/adjudication status as of closeout, and model-error layer are distinct. No locked forecast, phase state, frozen source or release changed.

All five existing validators passed locally before submission. The repository validator retains two pre-existing warnings. Hosted pull-request and production checks apply to the submitted and merged commit respectively.
