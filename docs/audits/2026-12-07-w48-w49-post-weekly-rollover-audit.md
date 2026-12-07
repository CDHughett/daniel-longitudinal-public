# 2026-12-07 W48/W49 Post-Weekly-Rollover Integrated Integrity Audit

**Audit date:** 2026-12-07  
**Repository:** CDHughett/daniel-longitudinal-public  
**Working branch / draft PR:** `weekly/2026-w48-w49-rollover` / [PR #41](https://github.com/CDHughett/daniel-longitudinal-public/pull/41)  
**Production baseline:** `078fc2b064be1edbd30372cbed87c5f3f87259fe`  
**Independently reviewed initial HEAD:** `df2ba8ef06573ad4c47d6bfd61811fb6ba724a1f`  
**Corrected, validated pre-audit HEAD:** `2b24a35217be17753a0c49f7b6727d0a19543791`  
**Disposition:** **INTEGRITY PASS / CONDITIONAL GO to Batch 5**. All five official validators passed on the corrected pre-audit PR state; new validation is required on the audit-bearing and final integrated heads. This audit is not merge approval, a published release, or proof of biological adaptation.

---

## Scope and method

Reopened the retained private v1.42 workbook directly from its original XLSX bytes, reading Daily Biomarkers, Sleep Log and Training Blocks cells and accompanying notes independently of the public extract. Recomputed the comparable W47 means from retained v1.41. Inspected the retained December Week 43 narrative text and PDF metadata. Re-fetched the five public CSV files at immutable production and candidate commit IDs and compared raw byte prefixes; checked parsed widths, key uniqueness, appended counts, source-supported date normalization, numeric fields, training exposure and sleep-stage arithmetic. Recomputed the twelve validator-required W48 report values. Compared the original W48 report and historical changelog content with the updated files, checked W49 and current-facing surfaces, and inspected the complete changed-path list. Verified official GitHub Actions logs and step conclusions.

The local environment cannot resolve GitHub for a direct Git clone; repository-wide Python execution therefore occurred in the existing official GitHub Actions workflow, not a locally reconstructed repository. A draft PR was opened solely to initiate the existing pull-request checks ahead of the final integration gate; it does not authorize merge. This is an independently recomputed archive/source-integrity audit within the same assistant-led workflow, not a separate external auditor's assurance, independent verification of actual exercise execution, provider measurements, clinical validity or causal biology.

## 1. Source identity and admissibility

| Property | Verified |
|---|---|
| Controlling retained source | `Daniel_Dataset_v1.42` |
| Exact source size | 374,567 bytes |
| SHA-256 | `bab3bac07f9b22a745e0d27f6ad94f625351099de474733c3f4bed37c3878ef7` |
| Coverage | Internal W48, 2026-11-30 through 2026-12-06 |
| Manifest | [v1.42 registration](../../data/source_provenance/daniel_dataset_private_manifest.csv), registered |
| Daily Biomarkers | 7 source rows |
| Sleep Log | 7 source rows; six Low and one Medium REM-confidence labels |
| Training Blocks | 14 source entries: 13 completed B1/LI sessions plus one scheduled LI-rest placeholder |
| Private narrative | December Week 43 / internal W48; 421,780 bytes; 40 PDF pages; SHA-256 `0af7a5fcab31c7a88ee7b9b1d1766beb652c4b20201a226d3096992b131d4f5a` |

The earlier Batch 0 conversational report incorrectly identified the narrative as eight pages; original PDF inspection establishes 40. Its exact byte size and SHA-256 agree with the earlier fingerprint; the prior page-count error was not introduced into public dataset rows or the weekly report. No source bytes changed. The narrative title uses a different private sequence from the public internal reporting index; the date window controls.

The first two Daily Biomarkers dates are Excel serials 46356 and 46357; later dates use day numbers 2–6. Training dates mix serials and day numbers (including November 30's LI row); Sleep Log serials 46356–46362 establish the seven-date sequence. Only public keys were normalized. The private workbook, complete private narrative and Digital Wellbeing screenshots remain outside the public tree.

## 2. Historical byte integrity and governed appends

| CSV | Original bytes preserved | Baseline rows | Audited rows | Append | Prefix |
|---|---:|---:|---:|---:|---|
| Daily biomarkers | 57,508 | 294 | 301 | 7 | Exact |
| Canonical sleep | 128,652 | 294 | 301 | 7 | Exact |
| Training blocks | 129,416 | 474 | 487 | 13 | Exact |
| Context events | 30,218 | 62 | 64 | 2 | Exact |
| Private-source manifest | 17,011 | 42 | 43 | 1 | Exact |
| Total | 362,805 |  |  | 30 | 5/5 |

Pinned Git blob identities, original → appended:

- Daily: `13a06ec1b39141438c112fe5f94ffb341ae3b869` → `7b7d1300185ff4f16354ae7259c8be1d957fb192`.
- Sleep: `732ba1bb57006e38f5df51eb168e956554dc0a35` → `91ee6e4999204503a6d50ebc530725b829f4dcb9`.
- Training: `072690ea20acb7757be0b3b395b595fab280f8e8` → `0d170138ce09964e3028202ccaf37ed6f807a202`.
- Context: `51c8737726d2f3021f9062f12d15ce89ce4f95c2` → `0f2c559b9a1476833d843dbe716127973378a22a`.
- Manifest: `938cb6afb86ac7e443065684821a1a1ae32c39dd` → `6409bfd5bc7a2057aaa69c6b1bfd59072c928752`.

All five parsed CSVs have consistent widths and unique primary keys; all historical bytes, not merely historical values or row counts, are retained. The protected 325 training-session prefix through 2026-08-30 also passed the official machine-readable validator. All daily and canonical sleep records are continuous through 2026-12-06, and no completed training extends beyond that boundary.

## 3. Source-to-public reconciliation and arithmetic

- 35/35 Daily Biomarkers numeric field comparisons (weight, structured HRV, resting HR, daily average HR and wearable skin temperature) matched.
- 42/42 structured Sleep Log numeric pairs (total, deep, light, REM, HRV and sleeping HR) matched, plus 21/21 additional awake-minute, awakening-count and efficiency comparisons against structured/annotated sources. All 14 daily/sleep date keys, seven stage-minute sums and 21 derived stage percentages matched within one-decimal rounding.
- All 13 completed training rows matched source date, block, duration, reported intensity and HR range, distance availability/value, RPE and fed/fasted state. December 4's LI-rest placeholder correctly creates no completed row. These are transcription checks; source-reported distance, prescribed HR, relative loads and delayed mechanical adaptation are not independently verified.
- 7 B1 sessions = 405 min / 23.04 approximate logged miles. Running 15 min is already included; walking 390 min includes December 3's five-minute incidental extension. Six LI sessions = 270 min. Total 675 min / 13 sessions. W47–W48 together = 1,345 min / 26 sessions, six standardized running exposures and two scheduled LI recovery days.
- Context events `2026-12-03-01` (December 3–6) and `2026-12-04-01` (December 4–6) are bounded and source-located. The absorbed classifications describe retained immediate ordinary function, not physiological success, resolved strain or causal effect. No duplicate event is needed for routine cycle repetition or qualitative step-up control.

| Validator-required metric | W48 independently recomputed | Report |
|---|---:|---|
| Morning bodyweight | 227.9 lb | Match |
| Daily biomarker HRV | 66.1 ms | Match |
| Resting heart rate | 47.4 bpm | Match |
| Daily average heart rate | 61.7 bpm | Match |
| Sleep HRV | 66.9 ms | Match |
| Sleep average heart rate | 47.6 bpm | Match |
| Total sleep | 7h29m | Match |
| Deep sleep | 1h29m | Match |
| REM sleep | 50m | Match |
| B1 sessions | 7 | Match |
| Load Integration sessions | 6 | Match |
| Total formal training | 675 min | Match |

Sleep totals: 3,141 min, deep 621 min, REM 349 min. W47 retained source independently reproduces 3,073, 687 and 510 min respectively. The W48 460-minute target is exceeded on two nights; net weekly shortfall relative to seven targets is 79 minutes (not measured physiological debt). EQ mean 9.51; sleep score mean 85.7. Waking weights are separate from six post-GI and one pre-GI post-B1 readings; the report's aggregate post-B1 NA is appropriate. The lower W48 overnight HRV mean and higher resting/sleeping HR means remain visible, as do the final Moderate/Caution signal and subjective unilateral-control improvement.

### Source limitations retained

December 3 structured daily average HR 60 versus training note 61 bpm; December 6 structured skin temperature 96.22°F versus sleep note 96.49°F; December 5 activity overview 1,723 versus detail 1,703 kcal. December 1 additionally records an activity overview/detail discrepancy of 1,464 versus 1,440 kcal; neither activity-energy series is imported. Dedicated daily fields control the public corresponding series. Source-note discrepancies remain privately preserved, not averaged or corrected by assumption. December 3's denied 18-minute nap is excluded; 430/460 = 93.5% overnight efficiency, and device sleep score/debt remain uncorrected outputs. Distinct HRV streams and wearable stage/awake estimates remain bounded. No new numbered DQ issue is needed for excluded or explicitly separated values; DQ-011 remains unchanged.

## 4. Report history and current-state coherence

The original W48 report content is an exact prefix of the closed report after replacing only the standardized status header (Active → Closed). Its December 1 prospective framing and entire December 3 dated amendment remain exact. The retrospective section occurs once. The earlier changelog suffix is preserved exactly; later entries document historical integration rather than rewrite original pending language.

W49 is Active, December 7–13, with **Recovery-informed preparatory progression and resource-allocation follow-up**; W48 is Closed. The broader Phase 2 consolidation / lock-in observation state remains unchanged. No W49 outcome, finalized new loading prescription or preregistration claim is assigned. The proposed December 7–20 development interval is an observation plan, not authority to increase demand.

README, LATEST, INDEX, START_HERE, CONCEPTS, OBSERVER_QUICKSTART, NEWCOMER_PATH, DATA_COVERAGE and CHANGELOG were reviewed against the existing coherence expectations. All required current-state pointers, coverage counts and report metric labels agree after the link correction below. Official core validation confirms 44 contiguous weekly reports W06–W49 and one active W49 report.

The December 3 wake-date sleep preceded the event; December 3 daytime is mixed, and December 4–6 are the first complete post-event days represented. W49 is the first full project week; December 6–12 is the first full post-event device week. No outcome is assigned to the digital exposure or physiological response. Batch 5 source integration, December 10 checkpoint and December 31 review remain distinct.

## 5. Findings and actual official validation

Initial official PR run [47846659890](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/47846659890), tied to `df2ba8ef06573ad4c47d6bfd61811fb6ba724a1f`, checked GitHub's synthetic PR merge against the pinned production baseline. Core validator reported one error: missing internal anchor in INDEX.md to the W48 retrospective heading. Nine core checks passed and two historical sleep warnings persisted; downstream steps were skipped. The audit does not conceal this failure.

Narrow correction [2b24a35](https://github.com/CDHughett/daniel-longitudinal-public/commit/2b24a35217be17753a0c49f7b6727d0a19543791) replaced the unsupported fragment with the valid W48 report path. No report content, historical CSV, schema or validator was changed. The Batch 2 REM display correction (50m rather than 0h50m) had already been applied before this audit and independently verified.

Official PR rerun [47846889412](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/47846889412) completed successfully against the synthetic merge of corrected head `2b24a35217be17753a0c49f7b6727d0a19543791` into the pinned baseline; checkout log identifies that merge (short SHA `ab63fba`). Individual steps were read:

| Official validator | Actual result |
|---|---|
| Core repository | PASS: 0 errors, 2 known historical warnings, 10 passed checks |
| Machine-readable layer | PASS: 0 errors, 0 warnings |
| Latest weekly rollover | PASS: W48 window, 7/7/13 source-derived rows and v1.42 registration |
| August snapshot cross-layer | PASS |
| Post-release coherence | PASS |

Core warnings remain historical canonical sleep-stage differences (2026-03-31 +16 min, 2026-04-02 +14 min) and DQ-001 awake/awakening duplication on 14 dates. No historical correction is authorized here. Forty checksum entries across 12 manifests passed, as did the protected RingConn exports, 38-record model-error registry and published release metadata. This run validates the corrected **pre-audit** PR state, not any subsequent audit or Batch 5 commit.

## 6. Privacy and protected governance

The complete baseline-to-corrected-head comparison contained only the 16 expected paths: five structured CSVs, two weekly reports (one new) and nine current-facing documents. No binary attachment, raw private narrative, screenshot, snapshot, source-export, model-error registry, phase declaration, schema, validator, release metadata or workflow file was changed. Review of new contextual descriptions confirms bounded ordinary-life reporting rather than publication of unnecessary private financial or relationship details. This scoped privacy review does not independently re-adjudicate previously published November source artifacts.

041–046 remain closed; 047–050 remain open, forecast-locked and unscored; formal Phase 2D undeclared; November provider-result admissibility, transcription and molecular intake pending; DQ-011 unchanged. Published v1.1.0, frozen release identity and version/all-versions DOIs remain unchanged. Production main was still at `078fc2b064be1edbd30372cbed87c5f3f87259fe` during this audit. No merge, new prediction, experiment registration or release action occurred.

## 7. Disposition and next gate

Batches 0–3 plus the narrow navigation correction satisfy the scoped integrity audit. Proceed to Batch 5 on the same isolated branch and draft PR; preserve the exact nine screenshot source identities and the original December 3 comparison methodology, without assigning physiological causation or duplicate context events. Re-run the official validators on the integrated final PR state, review the full diff including audit and digital follow-up, require independent review and explicit owner merge approval, then verify actual post-merge production CI and package verification if a merge is subsequently authorized. The audit-bearing commit requires its own CI confirmation; no green result is asserted for a future commit. **Do not merge on the strength of this audit alone.**

## 8. Dated Batch 5 integration addendum — 2026-12-07

Audit-bearing head `7c2c836db515e291cfc6c4c5dded7d5c30dc7662` passed all five official validators in [PR run 47847477321](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/47847477321). The [initial resource-allocation follow-up](../../docs/methodology/2026-12-07-resource-allocation-pivot-initial-followup.md) separately reopened nine supplied images, checked exact byte sizes and SHA-256, visually matched the displayed source panels, recomputed aggregate comparisons from the archived baseline, reconciled earlier partial capture and retained substitution evidence. Historical original screenshots were not available for rehashing in this intake. The exact v1.42 workbook was reopened for the initial three post-event wake dates. No historical data, structured row, source artifact, prediction, phase, release, validator or schema changes are intended. The original historical baseline, W48 and W49 framing and earlier audit text are preserved; only dated additions and current-facing navigation/summary updates are made. Final integrated validation and independent review remain required; this addendum does not claim a future CI result or authorize merge.
