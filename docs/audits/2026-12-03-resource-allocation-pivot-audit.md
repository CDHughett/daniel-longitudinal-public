# 2026-12-03 — Resource Allocation Pivot Integrity Audit

**Audit date:** 2026-12-03  
**Production baseline:** `c2e13e0c4b229628de6eb2955681b412b70c4ed4`  
**Reviewed pre-audit head:** `ab904b41ee8e676c826532c2aa88369355c243ae`  
**Working branch:** `docs/2026-12-03-resource-allocation-pivot`  
**Disposition:** Source reconciliation and documentation scope PASS; conditional integration only after official five-validator CI succeeds on the final PR head. This is an archive integrity review, not independent external review, verification of platform enforcement, or a physiological outcome assessment.

## 1. Scope and source reinspection

The separate audit pass reopened all fifteen supplied private JPEGs, visually reconciled displayed dates, app labels, durations, notification totals, opens and screen-time summaries, recomputed SHA-256 from accessible bytes and verified image dimensions and lengths against the [historical exposure record](../methodology/2026-12-03-digital-exposure-transition.md). All 15 exact-file hashes and byte counts match; 15 images of 626 × 1536 pixels total 416,174 bytes. These identify the supplied files, not authenticated original handset exports or independently verified capture dates. No private JPEG is part of the proposed public diff. Exact copies should remain privately retained by the operator.

| Complete device interval | X min | ChatGPT min | X notifications | X opens | ChatGPT notifications |
|---|---:|---:|---:|---:|---:|
| 2026-11-08–14 | 1,854 | 973 | 7,896 | 4,289 | 236 |
| 2026-11-15–21 | 1,995 | 1,269 | 9,122 | 4,937 | 289 |
| 2026-11-22–28 | 1,247 | 854 | 6,561 | 3,478 | 100 |
| Total | 5,096 | 3,096 | 23,579 | 12,704 | 625 |

Independent arithmetic recomputation from the displayed totals gives combined app time 8,192 minutes (136h32m), 390.10 minutes/day over 21 days, X 242.67 minutes/day, ChatGPT 147.43 minutes/day, X notifications 1,122.81/day and X opens 604.95/day. The two matching full-device headline weeks yield an estimated denominator of 7,826 minutes from rounded daily averages, with 6,091 combined app minutes (77.83%); X 49.18%, ChatGPT 28.65%, arithmetic remainder 22.17%. The separate screen-time balance metric is not substituted. Weekly total and daily display rounding are not silently reconciled.

Partial Nov 1–7 (two visible days) and Nov 29–Dec 5 (through partial Dec 3) records are retained separately; no missing days are imputed and no chart bars are digitized. Repeated X notification summaries are corroborating views, not duplicate counts. The cropped app-open headings remain a source identification limitation, especially W45; other windows have matching notification totals and week labels. No task-specific ChatGPT share, actual interruption count, recovered hours, or physiological mechanism is verified.

## 2. Diff and preservation

Comparison of the immutable base and reviewed head returns eight commits ahead, zero behind, and exactly seven changed paths, with 167 additions and 15 deletions:

- `TELEMETRY.md` and `WHY_PUBLIC.md`: bounded current-status revisions preserving historical public telemetry and source authority; inactive is not a claim of permanent account loss.
- `docs/methodology/2026-12-03-digital-exposure-transition.md`: new source-supported baseline; no raw images.
- `reports/2026-W48.md`: additive dated amendment; original December 1 text is an exact prefix of the reviewed document.
- `LATEST.md`, `INDEX.md`, `CHANGELOG.md`: additive status, navigation and Unreleased registration.

The reviewed diff contains no historical report edits, structured CSV or schema changes, validation code changes, snapshot edits, release metadata edits, protocol or experiment registration changes, or model-error updates. Main was still identical to the stated baseline at the time of this audit. The archive retains Phase 2 — Load Integration / Consolidation / lock-in observation, W48 Active and its existing concurrent preparatory-load repeatability / recovery and mechanical continuity observation posture. Records 047–050 remain open, forecast-locked and unscored. The published v1.1.0 release identity and DOI lineage are unaffected by this documentation-only proposal.

## 3. Temporal and interpretive coherence

The dated [W48 amendment](../../reports/2026-W48.md#dated-contextual-amendment-2026-12-03-resource-allocation-pivot) preserves an outcome-free observation question, the original weekly prescription and modification rules, and a separate contextual exposure classification. Calendar verification confirms the 21-day Nov 8–28 and Dec 6–26 device-week windows are Sunday–Saturday; the 14-day Nov 8–21 and Dec 6–19 screen-time comparisons are likewise aligned. The nominal daily 28-day Nov 5–Dec 2 / Dec 3–30 comparison keeps Dec 3 mixed. Canonical overnight records use wake dates, making Dec 4 the first fully post-transition wake date; Dec 4–31 is a separate matched 28-night window. Actual coverage controls all analyses. The November assessment and concurrent training changes preclude a stable controlled baseline.

The current public structured endpoint is Nov 29. No Dec 3 context row is permissible yet under the represented-interval constraint; an admissible source and supported closed-vocabulary retrospective outcome classification are also required. If absent, the event remains narrative. No new forecast, physiological conclusion, causal claim, phase declaration, or training progression is warranted by the documentation.

## 4. Validation and integration boundary

The [official workflow](../../.github/workflows/validate.yml) runs all five read-only validators on pull requests: core repository, machine-readable layer, latest weekly rollover, August snapshot cross-layer, and post-release coherence. The isolated documentation branch is not a weekly rollover branch, so its push does not itself establish a completed required CI check. This audit record is written before the PR validation run; no official pass is asserted here. Integration requires successful validation on the final PR head and normal protected-main controls. Confirm production commit and post-merge checks separately; do not represent Unreleased maintenance as a new published release.

Residual limitations are the device's unknown counting semantics, partial source coverage, subjective scope of associated work, mixed transition exposure, lack of outcome data, and lack of an external independent reviewer. These do not prevent bounded archival preservation. They do prevent causal or clinical inference.

### CI finding and correction — 2026-12-03

The first [PR validation run](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/47138924599) failed the core repository validator on five internal Markdown anchors pointing to the dated W48 amendment (double-hyphen slug); the other four validators were skipped. Nine core checks passed and two pre-existing canonical sleep warnings remained. The amendment heading was simplified to remove the separator and all five links were corrected to the single-hyphen slug. This is a navigation-only correction; the original W48 opening, evidence record, amendment body, historical data and validator code are unchanged. Final validation must be verified on the corrected head before merging.
