# Newcomer Path

This is an optional extended learning path for someone who already understands the five-minute orientation and wants to study the archive in depth.

It is not required before using the observer audit route or inspecting the data.

The sequence moves from scope → current state → data → provenance → interpretation → prediction → governance.

---

## Step 1 — Establish the Archive Boundary

If you arrived through the README and START_HERE path, do not reread those documents.

If you landed here directly, begin with [`START_HERE.md`](./START_HERE.md).

Then read:

[`../ASSUMPTIONS_AND_BOUNDARIES.md`](../ASSUMPTIONS_AND_BOUNDARIES.md)

Understand first that this is a governed N-of-1 observational archive under incomplete real-world environmental control.

Do not begin by treating a favorable biomarker or performance observation as a population claim.

---

## Step 2 — Read the Current State

Read:

[`../LATEST.md`](../LATEST.md)

This establishes the active weekly window, current phase, immediate weekly operating posture, broader Phase 2 substate, closed model-error state, current data-quality items, and completed August snapshot status.

---

## Step 3 — Learn What Is Actually Structured

Read:

[`../data/DATA_COVERAGE.md`](../data/DATA_COVERAGE.md)

The current machine-readable core includes:

- [`../data/daily_biomarkers_v1.csv`](../data/daily_biomarkers_v1.csv)
- [`../data/sleep_longitudinal_v1.csv`](../data/sleep_longitudinal_v1.csv)
- [`../data/training_blocks_v1.csv`](../data/training_blocks_v1.csv)
- [`../data/context_events_v1.csv`](../data/context_events_v1.csv)

Current row counts and coverage endpoints are maintained in [`../data/DATA_COVERAGE.md`](../data/DATA_COVERAGE.md) rather than repeated here.

---

## Step 4 — Read the Data Contract

Read:

[`../schemas/machine-readable-layer-v1.md`](../schemas/machine-readable-layer-v1.md)

Pay particular attention to:

- measured versus subjective fields
- contextual classifications
- missingness
- `source_ref`
- the v1 `duration_min` compatibility rule
- context-event classification
- cross-file relationships

Historical source uncertainty is preserved rather than normalized into unsupported precision.

---

## Step 5 — Inspect Provenance

Read:

- [`../data/source_provenance/README.md`](../data/source_provenance/README.md)
- [`../data/source_exports/`](../data/source_exports/)
- [`../MEASUREMENT_SOURCES.md`](../MEASUREMENT_SOURCES.md)

The archive distinguishes private curated sources from byte-preserved provider exports.

Private `Daniel_Dataset_v1.x` sources remain private, while row-level source locators and available exact-file SHA-256 values provide a public provenance trail.

---

## Step 6 — Inspect Data Quality

Read:

[`../data/DATA_QUALITY_NOTES.md`](../data/DATA_QUALITY_NOTES.md)

This is important because machine-readable does not mean error-free.

Look for unresolved findings, corrected findings, source conflicts, and restrictions on automatic correction.

---

## Step 7 — Read the Most Recent Closed Week

Start with:

[`../reports/2026-W48.md`](../reports/2026-W48.md)

Examine November 30–December 6's seven daily biomarker rows, seven canonical sleep records and thirteen completed training-session records. W48 preserves the original Active question and December 3 amendment and closes as **preparatory-load reproducibility with variable recovery and emerging unilateral control** after seven B1, six LI and one scheduled LI rest. Fifteen running minutes were recorded *within* three B1 sessions; the week totals **675 formal minutes**. Daily HRV averaged **66.1 ms**, separate overnight HRV **66.9 ms**, and sleep **7h29m**. Late-week recovery variability, low-confidence REM, preliminary unilateral control improvement and the dated context transition remain visible. Familiar execution does not establish biological improvement or full mechanical clearance. Compare [W47's first preparatory cycle](../reports/2026-W47.md) with [W49's outcome-free Active question](../reports/2026-W49.md).

The point is to see how the archive moves from recorded values and observations toward bounded retrospective interpretation.

---

## Step 8 — Inspect the August Testing Cycle

Read:

- [`../methodology/2026-08-snapshot-collection-plan.md`](../methodology/2026-08-snapshot-collection-plan.md)
- [`../snapshots/2026-08/2026-08 Epoch.md`](../snapshots/2026-08/2026-08%20Epoch.md)
- [`../reports/2026-W33.md`](../reports/2026-W33.md)
- [`../reports/2026-08-biological-snapshot.md`](../reports/2026-08-biological-snapshot.md)
- [`../data/model_error/record_043_closure.md`](../data/model_error/record_043_closure.md)

Review collection conditions, source artifacts, recorded deviations, completed TruDiagnostic integration, and the distinction between preserved source evidence, retrospective biological synthesis, and the fixed Record 043 adjudication.

Earlier contemporaneous documents may correctly describe TruDiagnostic results as pending or Record 043 as open because those statements were true when written. Use the current synthesis and closure files above for the completed August state. The [November partial epoch](../snapshots/2026-11/2026-11%20Epoch.md) holds four checksum-registered physical artifacts. The [source review](../snapshots/2026-11/physical-source-adjudication.md) records DEXA integration and the remaining evidence gaps.

---

## Step 9 — Understand Prediction Accountability

Read:

- [`../data/model_error/WHAT_THIS_LAYER_IS.md`](../data/model_error/WHAT_THIS_LAYER_IS.md)
- [`../data/model_error/README.md`](../data/model_error/README.md)
- [`../methodology/2026-11-snapshot-collection-plan.md`](../methodology/2026-11-snapshot-collection-plan.md)
- [`../methodology/open_prediction_evaluation_plan_047_050.md`](../methodology/open_prediction_evaluation_plan_047_050.md)
- [`../docs/methodology/valid_prediction_criteria.md`](./methodology/valid_prediction_criteria.md)
- [`../docs/methodology/UDI_framework_v1.md`](./methodology/UDI_framework_v1.md)

UDI canonically means **Unobstructed Delta Index**.

It is an experimental directional prediction-error framework for eligible magnitude-based records. State and trajectory predictions are evaluated separately through concordance rather than forced into magnitude UDI.

The prediction layer exists for calibration, not authority. The current register has **two closed November physical forecasts (049 and 050)** and **two open molecular forecasts (047 and 048)**, alongside closed historical records 041–046. Artifact presence alone does not make a scored result. The 2026-10-19 prospective plan fixes DunedinPACE, SymphonyAge, DEXA and relative VO₂max scoring; mere source-file presence or familiar training does not prove improvement or Phase 2D eligibility.

---

## Step 10 — Understand Future Model-Error Semantics

Read:

[`methodology/model_error_schema_v2.md`](./methodology/model_error_schema_v2.md)

The future schema separates:

```text
registration_status
```

from:

```text
model_calibration_scope
```

because a prospectively locked prediction can also be generated by a subject-calibrated model.

This design note does not rewrite existing protected records.

---

## Step 11 — Read Governance and Phase Rules

Read:

- [`../GOVERNANCE.md`](../GOVERNANCE.md)
- [`../METHODOLOGY_AND_CONTROLS.md`](../METHODOLOGY_AND_CONTROLS.md)
- [`../PHASE_MAP.md`](../PHASE_MAP.md)
- [`../PHASE_DECLARATION_CRITERIA.md`](../PHASE_DECLARATION_CRITERIA.md)

Understand the distinction between:

- candidate evidence
- immediate weekly operating posture
- broader operating substate
- formal retrospective declaration

and why favorable execution does not automatically authorize progression.

---

## Step 12 — Review AI Assistance

Read:

[`AI_ASSISTANCE.md`](./AI_ASSISTANCE.md)

AI may help with structuring, drafting, analysis, validation code, and registered predictions. It is not a source-evidence class and cannot override stronger source evidence.

---

## Step 13 — Run or Inspect Validation

Read:

- [`../tools/README.md`](../tools/README.md)
- [`../VERIFICATION.md`](../VERIFICATION.md)

The current read-only tools are:

```text
tools/validate_repository.py
tools/validate_machine_readable.py
tools/validate_august_snapshot.py
tools/validate_coherence.py
```

GitHub Actions runs all current validators on pushes to `main` and pull requests.

---

## Step 14 — Use the Full Index

After the first pass, use:

[`../INDEX.md`](../INDEX.md)

for the complete repository map.

---

## What You Should Understand After This Path

You should be able to distinguish:

- source evidence from curated data
- public data from private-source provenance
- objective/source-transcribed values from subjective fields
- daily data from session data and bounded events
- active collection from closed-window interpretation
- prediction registration from later outcome scoring
- model error from biological deterioration
- phase evidence from phase declaration
- immediate weekly posture from broader phase-map state
- AI assistance from source authority
- mechanical validation from scientific validity

That distinction is the core of the archive architecture.
