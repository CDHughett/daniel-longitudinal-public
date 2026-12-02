# 2026-12-01 — W47/W48 post-weekly rollover audit

**Scope:** Independent source reread and branch reconciliation after Batches 1–3, before production merge.  
**Production baseline:** `bea41d58d55eee0fc5334b601c4c4cd08c184b75` (protected main; prior production validation and Unreleased package verification passed).  
**Audited pre-audit branch head:** `30020e2768aea4008baf4eb766bdfe05782b55b5`.  
**Window:** Internal W47, November 23–29, 2026 (ISO W48); internal W48 opens November 30–December 6.  
**Disposition:** Source and structural preflight passed. Official PR CI is a separate gate on the final audit-inclusive head; no CI pass is claimed in advance of execution.

## 1. Exact retained source identity

The exact original workbook and completed private PDF were reopened from their retained uploaded bytes. SHA-256 was recomputed independently of the previously reported manifest:

| Retained private source | Bytes | SHA-256 |
|---|---:|---|
| Daniel_Dataset_v1.41 | 369420 | `6ce4cfb35a2e82b3146e8bf2e9a580974c9f4017583d0c1880ca85045e3301a0` |
| 2026-11 week 42 narrative | 391247 | `41f1481a2154b56a92b03810a790d10e99181c646bff892cd819c8edaf1d946b` |

The workbook Daily Biomarkers, Training Blocks, Sleep Log and completed Weekly Summary were inspected directly; the eight-page PDF narrative was text-extracted and checked for the window, classification and training sequence. The workbook identity agrees exactly with the appended [private-source manifest](../../data/source_provenance/daniel_dataset_private_manifest.csv). The PDF is retained privately as corroborating narrative, not a substitute structured-data source or a published source artifact. Neither full private file is in the proposed public changes.

## 2. Append-only integrity and source comparison

Each of the five existing CSV texts at production is an exact prefix of the corresponding branch text. Independent read-back comparisons of the appended records to the reopened workbook found:

| Layer | Prior count | Appended | Proposed count | Endpoint |
|---|---:|---:|---:|---|
| Daily biomarkers | 287 | 7 | 294 | 2026-11-29 |
| Canonical sleep | 287 | 7 | 294 | 2026-11-29 |
| Completed training | 461 | 13 | 474 | 2026-11-29 |
| Bounded context events | 59 | 3 | 62 | 2026-11-29 |
| Private-source manifest | prior registrations preserved | 1 | v1.41 latest | 2026-11-29 |

- **35/35 daily numeric pairs:** waking weight, structured daily HRV, daily resting HR, daily mean HR and wearable skin-temperature field, seven dates each.
- **42/42 core sleep numeric pairs:** total/deep/light/REM minutes, separate overnight HRV and sleeping HR; **21/21 additional sleep comparisons** for source-note awake minutes, awakening counts and reported efficiency. All seven stage-minute component sums reconcile with total sleep. This comparison establishes transcription, not device-stage accuracy.
- **14/14 daily/sleep ISO date keys** match the ordered source interval. Mixed full Excel serial and day-only source cells are normalized without editing the retained workbook.
- **13/13 completed training rows** match date/block identity, scalar duration, source-logged distance or blank, reported RPE, HR range and fed state. The source explicitly contains one November 27 LI Rest Day placeholder with no completed LI; it is excluded from training counts. Seven B1 and six LI IDs are distinct.
- Three bounded [context events](../../data/context_events_v1.csv) index preparatory LI resumption (Nov 23–29), standardized running (Nov 23–27) and transient autonomic/body-mass variation (Nov 27–29). The last event references the preceding Nov 26 baseline as comparison, not an extra event or causal assertion. Event treatment and labels are editorial, source-bounded classifications.

## 3. Independently reproduced W47 metrics

| Required metric | W47 | Basis |
|---|---|---|
| Morning bodyweight | 227.5 lb | 7 waking weights; 226.0–230.3 lb |
| Daily biomarker HRV | 66.1 ms | Structured daily series |
| Resting heart rate | 46.3 bpm | Daily RHR |
| Daily average heart rate | 62.6 bpm | Daily mean HR |
| Sleep HRV | 69.4 ms | Separate overnight series |
| Sleep average heart rate | 46.9 bpm | Overnight sleeping HR |
| Total sleep | 7h19m | 3,073 min / 7 nights |
| Deep sleep | 1h38m | 687 min / 7 nights; wearable estimate |
| REM sleep | 1h13m | 510 min / 7 nights; Low confidence |
| B1 sessions | 7 | 400 formal minutes / 22.58 miles logged (approximate) |
| Load Integration sessions | 6 | 270 formal minutes |
| Total formal training | 670 min | 13 completed sessions |

The [closed W47 report](../../reports/2026-W47.md) contains the exact Structured Weekly Metrics heading and all twelve required values, plus the additional noncomparable post-B1 bodyweight field NA. B1 totals 60 + 55 + 60 + 55 + 60 + 55 + 55 = 400 minutes (385 walking + 15 running). LI totals 55 + 45 + 35 + 45 + 45 + 45 = 270 minutes. Running is included within existing B1 records, not counted again. W46's 507 minutes were assessment-interrupted; the increase in duration is not a proportional measure of stress. All seven sleep totals (443, 452, 427, 421, 436, 437, 457) were below the 460-minute monitoring target.

## 4. Source-quality and interpretive boundaries

Structured daily HRV and evening wearable-displayed HRV are not silently reconciled: Nov 23 structured 58 ms versus note 54 ms; Nov 26 structured 67 ms, overnight 84 ms and evening 30 ms. Structured daily average HR governs Nov 23 (63 versus note 62 bpm) and Nov 27 (64 versus note 65 bpm). Original notes remain privately preserved; measurement windows are not proven equivalent. The public skin-temperature schema is not evidence of core temperature. Reported awake minutes and sleep onset definitions are not uniformly reconciled; stage percentages are derived from the preserved stage-minute fields rather than copied from inconsistent device/note denominators. All seven REM-confidence labels remain Low. Confirmed Nov 26 false-positive nap detection is not added to canonical sleep.

Nov 27 overnight HRV fell from 84 to 60 ms and sleeping HR rose from 45 to 51 bpm; waking mass rose from 226.0 to 228.9 lb and reached 230.3 lb Nov 28, then declined to 227.4 lb Nov 29. Subsequent overnight HRV/sleeping HR improved. The modified Thursday hinge/grip session precedes the observation, but causality, fluid/tissue mechanisms and durable recovery remain unresolved. The Friday LI rest was already scheduled. Reported immediate comfortable function, no morning pain and favorable weekly averages do not establish delayed impact adaptation, unrestricted lumbar clearance, formal VO2max improvement or a phase transition. Unilateral high-box step-up control is a specific observation, not a generalized deficit. Training HR bands and relative resistance loads are reported prescriptions, not verified segment-level HR or absolute plates/bar mass. Historical DQ-011 and existing sleep-quality warnings remain protected.

## 5. Report lifecycle, public coherence and protected tree

The original W47 prospective text is an exact prefix of the closed report after changing only the top-level Active status to Closed. The retrospective section is appended separately. [W48](../../reports/2026-W48.md) is Active, November 30–December 6, and explicitly initialized December 1 after its window began. No W48 outcomes or completed exposures are prefilled, and no preregistration claim is made. The weekly posture is Concurrent preparatory-load repeatability / recovery and mechanical continuity observation, distinct from Phase 2 — Load Integration / Consolidation / lock-in observation.

The nine current-facing documents agree on W48 Active/W47 Closed and current coverage: README, LATEST, INDEX, START_HERE, CONCEPTS, OBSERVER_QUICKSTART, NEWCOMER_PATH, DATA_COVERAGE and CHANGELOG. A separate read-back preflight checked 38/38 current-state markers and resolved 346 internal Markdown link paths against the branch tree (no unresolved paths; anchor semantics not separately asserted). Historical changelog entries are preserved; the new entry records resolution of issue #35 and active required-validation main protection.

Complete recursive Git-tree comparison at the audited pre-audit head: **264 baseline blobs / 265 proposed blobs; exactly 16 changed paths and no removed paths**, namely five CSVs, two weekly reports (one new), and nine current-facing documents. All other tracked blob identities match the baseline. The audit itself is the seventeenth intended path (second new file). This preserves historical closed reports, prior prediction records and UDI/concordance data, open locked unscored 047–050, August/November snapshot bytes and checksum manifests, methodology/phase criteria, all five validators and workflows, existing release metadata, and DQ-011. The published v1.1.0 tag/DOI/release identity is not modified. No new private workbook/PDF, raw archive or private operator narrative is committed. Four physical November artifacts already exist; privacy/content admissibility, structured provider result transcription, molecular intake and formal prediction adjudication remain separate work.

## 6. Official validation and merge gate

Independent source, arithmetic, prefix, lifecycle and tree checks passed before this audit commit. Local git checkout was unavailable in the execution environment (GitHub host resolution failed); no local execution of the official Python validators is claimed. The unchanged [Repository validation workflow](../../.github/workflows/validate.yml) runs the five official validators on pull requests:

- core repository
- machine-readable layer
- latest weekly rollover
- August snapshot cross-layer
- post-release coherence

The consolidated pull request must pass the required GitHub Actions `validate` job on the final audit-inclusive head before merge. Active ruleset 27950774 requires PRs and strict up-to-date passing validation, blocks deletion and non-fast-forward changes, and has no bypass actors. Owner authorization remains required in the working process. After merge, verify exact production commit and both repository validation and Unreleased package verification; the published v1.1.0 release remains frozen. No merge or production verification is represented as already completed by this audit.
