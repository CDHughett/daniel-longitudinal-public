# Observer Quickstart

This is the shortest technical inspection route for researchers, data reviewers, engineers, or skeptical readers.

The goal is not to summarize everything. The goal is to test whether the archive's claims, data, provenance, interpretation, and governance remain coherent when inspected from the bottom up.

---

## 1. Establish Scope

If you arrived here through the README or START_HERE path, do not reread them.

If you landed here directly, skim [`START_HERE.md`](./START_HERE.md) first.

Then read:

[`../ASSUMPTIONS_AND_BOUNDARIES.md`](../ASSUMPTIONS_AND_BOUNDARIES.md)

Confirm that the archive describes itself as a single-subject observational system under incomplete environmental control rather than a clinical trial or generalized intervention protocol.

---

## 2. Inspect Current State

Read:

[`../LATEST.md`](../LATEST.md)

Check that current phase, immediate weekly operating posture, broader Phase 2 substate, active report, closed model-error state, current data-quality items, and completed August snapshot status are separated from historical results and future expectations.

---

## 3. Inspect Machine-Readable Coverage

Read:

- [`../data/DATA_COVERAGE.md`](../data/DATA_COVERAGE.md)
- [`../schemas/machine-readable-layer-v1.md`](../schemas/machine-readable-layer-v1.md)

Then inspect the core structured files:

- [`../data/daily_biomarkers_v1.csv`](../data/daily_biomarkers_v1.csv)
- [`../data/sleep_longitudinal_v1.csv`](../data/sleep_longitudinal_v1.csv)
- [`../data/training_blocks_v1.csv`](../data/training_blocks_v1.csv)
- [`../data/context_events_v1.csv`](../data/context_events_v1.csv)

Use [`../data/DATA_COVERAGE.md`](../data/DATA_COVERAGE.md) for current row counts and endpoints; they are intentionally not duplicated here.

Check whether:

- identifiers are stable
- missingness remains visible
- subjective and measured fields are distinguishable
- context classification is bounded
- historical duration expressions preserve uncertainty rather than invent precision
- row-level `source_ref` values remain present

---

## 4. Inspect Source Provenance

For direct provider/device evidence, inspect:

[`../data/source_exports/`](../data/source_exports/)

For curated rows derived from private `Daniel_Dataset_v1.x` sources, inspect:

[`../data/source_provenance/`](../data/source_provenance/)

The private-source manifest registers SHA-256 only when the exact retained private file was available. A missing hash is intentionally left missing rather than reconstructed.

---

## 5. Inspect One Closed Report and Its Evidence

Open the most recent closed report:

[`../reports/2026-W48.md`](../reports/2026-W48.md)

Check W48's original Active question and December 3 dated amendment separately from its **preparatory-load reproducibility with variable recovery and emerging unilateral control** closeout. Audit seven B1 (405 formal min / 23.04 approximate logged mi), six LI (270 formal min), **675 formal min / 13 sessions**, waking mass (227.9 lb), distinct Daily Biomarkers HRV (66.1 ms), overnight Sleep Log HRV (66.9 ms) and mean sleep (7h29m). Verify December 4 scheduled LI rest creates **no completed LI session**, and 15 running minutes are already inside B1. Inspect the incidental December 3 walking extension, late-week recovery variability, confirmed false-positive nap exclusion and subjective unilateral control improvement without assigning causation. Compare [W47's first preparatory cycle](../reports/2026-W47.md) with [W49's outcome-free Active question](../reports/2026-W49.md). No November biological source result is evaluated here.

Ask whether the report:

- interprets retrospectively
- preserves unfavorable signals
- distinguishes daily HRV from sleep HRV
- distinguishes resting from sleeping heart rate
- avoids treating one subjective observation as a declared phase transition
- remains proportional to the underlying rows

---

## 6. Inspect One Snapshot

Use:

- [`../snapshots/`](../snapshots/)
- [`../SNAPSHOT_LOG.md`](../SNAPSHOT_LOG.md)
- [`../EPOCH_INDEX.md`](../EPOCH_INDEX.md)
- [`../methodology/2026-08-snapshot-collection-plan.md`](../methodology/2026-08-snapshot-collection-plan.md)
- [`../reports/2026-08-biological-snapshot.md`](../reports/2026-08-biological-snapshot.md)
- [`../snapshots/2026-11/2026-11 Epoch.md`](../snapshots/2026-11/2026-11%20Epoch.md) — partial November physical intake, not a complete biological integration

Check source identity, timing, preparation conditions, checksum coverage, missingness, and whether interpretation remains distinct from artifact preservation. August has completed biological integration; November's four physical files remain archived without completed source-content/privacy admissibility or numerical/Molecular scoring.

Earlier contemporaneous files may correctly retain then-current language such as provider results pending. Current completion state is controlled by `LATEST.md`, the August retrospective synthesis, source-provenance reconciliation, and the closed Model Error 043 record.

---

## 7. Inspect Prediction Accountability

Read:

- [`../data/model_error/WHAT_THIS_LAYER_IS.md`](../data/model_error/WHAT_THIS_LAYER_IS.md)
- [`../data/model_error/model_error_gap_v1.csv`](../data/model_error/model_error_gap_v1.csv)
- [`../docs/methodology/valid_prediction_criteria.md`](../docs/methodology/valid_prediction_criteria.md)
- [`../methodology/2026-11-snapshot-collection-plan.md`](../methodology/2026-11-snapshot-collection-plan.md)
- [`../methodology/open_prediction_evaluation_plan_047_050.md`](../methodology/open_prediction_evaluation_plan_047_050.md)

Check whether predictions were registered before outcomes, remained bounded and falsifiable, and stayed visible when wrong. **041–046 are closed; 047–050 are open November 2026 forecasts**, with no provider-admissible outcome transcribed or scored in the registry. Four November physical source artifacts are archived, not equivalent to scored outcomes. Verify the 2026-10-19 registration, source/precision rules, blank outcome/error fields and frozen thresholds. Do not add 047–050 to UDI or concordance until formal closure.

For future model-error schema semantics, see:

[`../docs/methodology/model_error_schema_v2.md`](../docs/methodology/model_error_schema_v2.md)

---

## 8. Inspect Governance

Read:

- [`../GOVERNANCE.md`](../GOVERNANCE.md)
- [`../PHASE_DECLARATION_CRITERIA.md`](../PHASE_DECLARATION_CRITERIA.md)
- [`../PHASE_MAP.md`](../PHASE_MAP.md)
- [`../data/DATA_QUALITY_NOTES.md`](../data/DATA_QUALITY_NOTES.md)

Look for whether corrections, phase decisions, prediction closure, and source conflicts are handled under declared rules rather than outcome preference.

When `LATEST.md` uses the weekly operating posture `Recovery-informed preparatory progression and resource-allocation follow-up` while `PHASE_MAP.md` retains the broader `Consolidation / lock-in observation` substate, treat the former as W49's open question and the latter as unchanged Phase 2 governance. W48's preparatory-load reproducibility with variable recovery and emerging unilateral control and W47's preserved functional economy under structured concurrent expansion are bounded historical functional evidence, not proof of improved VO₂max, durable adaptation, unrestricted lumbar clearance, pivot benefit or formal Phase 2D. W43–W46 remain earlier recovery/restraint and re-entry records.

---

## 9. Run Validation

Core mechanical/governance validator:

```text
python tools/validate_repository.py
```

Machine-readable semantic validator:

```text
python tools/validate_machine_readable.py
```

Latest weekly rollover validator:

```text
python tools/validate_weekly_rollover.py
```

August snapshot cross-layer validator:

```text
python tools/validate_august_snapshot.py
```

Post-release coherence validator:

```text
python tools/validate_coherence.py
```

See [`../tools/README.md`](../tools/README.md).

GitHub Actions runs the current validators on pushes to `main` and pull requests.

A validator pass is not a biological-validity claim.

---

## 10. Inspect AI-Assistance Boundary

Read:

[`AI_ASSISTANCE.md`](./AI_ASSISTANCE.md)

AI can assist with structuring, analysis, drafting, code, and governed prediction generation, but it is not an evidence source and cannot override the archive's source hierarchy.

---

## Quick Audit Sequence

This document is the audit route. Once scope is established, the shortest evidence-first sequence is:

```text
LATEST
  ↓
DATA_COVERAGE
  ↓
machine-readable schema + core CSVs
  ↓
source provenance / source exports
  ↓
one closed report + one snapshot
  ↓
model-error layer
  ↓
governance
  ↓
validators
```

---

## Evaluation Principle

A strong review should move:

```text
evidence
→ structure
→ interpretation
```

not:

```text
narrative
→ search for supporting evidence
```

Use [`FOR_OBSERVERS.md`](./FOR_OBSERVERS.md) as a reference/checklist when you need the governing distinctions behind this route. Use [`NEWCOMER_PATH.md`](./NEWCOMER_PATH.md) for an extended learning sequence, and [`../INDEX.md`](../INDEX.md) for complete navigation.
