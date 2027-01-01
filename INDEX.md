# Daniel Longitudinal Study — Index

This is the complete navigation map for the governed public longitudinal archive.

The repository separates evidence, structured data, interpretation, prediction, governance, and validation so those layers remain inspectable independently.

---

# Tier 1 — First Contact

Choose by task rather than reading every orientation document in sequence:

- [`README.md`](./README.md) — public front door and repository overview
- [`docs/START_HERE.md`](./docs/START_HERE.md) — five-minute conceptual orientation
- [`LATEST.md`](./LATEST.md) — volatile current state
- [`data/DATA_COVERAGE.md`](./data/DATA_COVERAGE.md) — public structured-evidence coverage
- [`docs/OBSERVER_QUICKSTART.md`](./docs/OBSERVER_QUICKSTART.md) — short skeptical audit route
- [`INDEX.md`](./INDEX.md) — exhaustive navigation

Optional deeper references:

- [`docs/CONCEPTS.md`](./docs/CONCEPTS.md) — terminology
- [`docs/NEWCOMER_PATH.md`](./docs/NEWCOMER_PATH.md) — extended learning curriculum
- [`docs/FOR_OBSERVERS.md`](./docs/FOR_OBSERVERS.md) — skeptical-review distinctions and checklist

---

# Current State

```text
Active phase:
Phase 2 — Load Integration

Weekly operating posture:
Conditional running duration development with the strength reference held

Broader Phase 2 substate:
Consolidation / lock-in observation

Active weekly window:
2026-W52

Most recent closed window:
2026-W51

Open model-error records:
047, 048 (prospectively locked November molecular forecasts; unscored)

Recently closed:
041, 042, 043, 044, 045, 046, 049, 050

Record 043:
closed / not supported — overall_improvement_not_met / over

Formal Phase 2D:
undeclared

August physical snapshot:
complete

August TruDiagnostic provider-result artifacts:
complete and checksum-registered

August structured molecular integration:
complete for currently represented fields

Current weekly posture:
recovery reassessment and traceable selected development around familiar B1/LI references, delayed mechanical/recovery observation and resource-allocation follow-up; no presumed provider results, forced loading or Phase 2D declaration
```

Current state source: [`LATEST.md`](./LATEST.md)

**December 3, 2026 contextual observation:** [Telemetry architecture](./TELEMETRY.md) · [Historical digital-exposure evidence and private-source inventory](./docs/methodology/2026-12-03-digital-exposure-transition.md) · [W48 dated prospective amendment](./reports/2026-W48.md#dated-contextual-amendment-2026-12-03-resource-allocation-pivot) · [W48 retrospective closeout](./reports/2026-W48.md). [Initial Batch 5 follow-up](./docs/methodology/2026-12-07-resource-allocation-pivot-initial-followup.md). Bounded context events represented through December 6; completed mixed device-week evidence registered, causal outcomes unassigned and phase unchanged.

**December 31 follow-up** · [Batch 6 retrospective](./reports/2026-12-31-resource-allocation-pivot.md) · [Device comparisons, calculations and source identities](./docs/methodology/2026-12-31-resource-allocation-sources.md)

---

# Machine-Readable Core

The structured public layer is:

| Dataset | Role |
|---|---|
| [`data/daily_biomarkers_v1.csv`](./data/daily_biomarkers_v1.csv) | daily physiology + bounded subjective state |
| [`data/sleep_longitudinal_v1.csv`](./data/sleep_longitudinal_v1.csv) | canonical sleep |
| [`data/training_blocks_v1.csv`](./data/training_blocks_v1.csv) | session-level training exposure |
| [`data/context_events_v1.csv`](./data/context_events_v1.csv) | bounded contextual/perturbation events |
| [`data/model_error/model_error_gap_v1.csv`](./data/model_error/model_error_gap_v1.csv) | prediction → outcome → error |

Live row counts/endpoints: [`data/DATA_COVERAGE.md`](./data/DATA_COVERAGE.md)
Schema: [`schemas/machine-readable-layer-v1.md`](./schemas/machine-readable-layer-v1.md)
Definitions: [`DATA_DICTIONARY.md`](./DATA_DICTIONARY.md)
Quality notes: [`data/DATA_QUALITY_NOTES.md`](./data/DATA_QUALITY_NOTES.md)

---

# Provenance

## Public Source Artifacts and Exports

- [`snapshots/`](./snapshots/)
- [`data/source_exports/`](./data/source_exports/)
- [`data/source_exports/ringconn/2026-07-21/`](./data/source_exports/ringconn/2026-07-21/)
- [`MEASUREMENT_SOURCES.md`](./MEASUREMENT_SOURCES.md)

## Private Daniel Dataset Provenance

- [`data/source_provenance/README.md`](./data/source_provenance/README.md)
- [`data/source_provenance/daniel_dataset_private_manifest.csv`](./data/source_provenance/daniel_dataset_private_manifest.csv)
- [Later source recovery ledger](./data/source_provenance/daniel_dataset_source_recoveries.csv) and its [registration rules](./data/source_provenance/README.md#later-recovery-addendum)

The manifest records exact-file SHA-256 only when the retained private source was actually available for hashing.

## August TruDiagnostic Source Reconciliation

- [`data/source_provenance/2026-08-trudiagnostic-reconciliation.md`](./data/source_provenance/2026-08-trudiagnostic-reconciliation.md)

This record preserves the distinction between provider-displayed administrative metadata and the contemporaneous repository collection record that controls the actual 2026-08-17 sample event and preparation conditions.

---

# Data and Biological Snapshot Layer

- [`data/biomarker_snapshot.csv`](./data/biomarker_snapshot.csv)
- [`data/epigenetic_longitudinal.csv`](./data/epigenetic_longitudinal.csv)
- [`data/bloodwork_longitudinal.csv`](./data/bloodwork_longitudinal.csv)
- [`SNAPSHOT_LOG.md`](./SNAPSHOT_LOG.md)
- [`EPOCH_INDEX.md`](./EPOCH_INDEX.md)
- [`snapshots/2026-08/2026-08 Epoch.md`](./snapshots/2026-08/2026-08%20Epoch.md)
- [`snapshots/2026-11/2026-11 Epoch.md`](./snapshots/2026-11/2026-11%20Epoch.md) — partial physical artifact intake; molecular reports pending
- [`methodology/2026-08-snapshot-collection-plan.md`](./methodology/2026-08-snapshot-collection-plan.md)
- [`data/source_provenance/2026-08-trudiagnostic-reconciliation.md`](./data/source_provenance/2026-08-trudiagnostic-reconciliation.md)
- [`data/model_error/record_043_closure.md`](./data/model_error/record_043_closure.md)

Current August physical and molecular source artifacts are preserved under [`snapshots/2026-08/`](./snapshots/2026-08/), with SHA-256 registration in the folder manifest.

November's four physical measurement files are archived under [`snapshots/2026-11/`](./snapshots/2026-11/) with a four-entry [`checksums.txt`](./snapshots/2026-11/checksums.txt). The epoch remains partial. The [physical-source review](./snapshots/2026-11/physical-source-adjudication.md) documents DEXA integration, the scored VO₂ observation, both physical closures, and pending molecular evidence.

---

# Reports

- [`reports/README.md`](./reports/README.md) — report lifecycle
- [`reports/2026-W52.md`](./reports/2026-W52.md) — current active report / Conditional running duration development with the strength reference held
- [`reports/2026-W51.md`](./reports/2026-W51.md) — most recent closed report / running reference week completed with varied recovery
- [`reports/2026-W48.md`](./reports/2026-W48.md) — earlier closed report / preparatory-load reproducibility with variable recovery and emerging unilateral control
- [`reports/2026-W47.md`](./reports/2026-W47.md) — earlier preserved functional economy under structured concurrent expansion
- [`reports/2026-W46.md`](./reports/2026-W46.md) — preceding closed report / controlled re-entry with selective expansion
- [`reports/2026-W45.md`](./reports/2026-W45.md) — preceding controlled-restraint closeout
- [`reports/2026-W44.md`](./reports/2026-W44.md) — earlier consolidated-reintegration report
- [`reports/2026-W43.md`](./reports/2026-W43.md) — earlier conditional-restoration context
- [`reports/2026-W42.md`](./reports/2026-W42.md) — earlier selective-continuity report
- [`reports/2026-W41.md`](./reports/2026-W41.md) — preceding conditional-repeatability closeout
- [`reports/2026-W40.md`](./reports/2026-W40.md) — first progression exposures
- [`protocols/load-integration-progression-exposures-2026-W40.md`](./protocols/load-integration-progression-exposures-2026-W40.md) — retrospective LI progression exposure reference
- [`reports/2026-W39.md`](./reports/2026-W39.md) — prior retention observation
- [`reports/2026-W37.md`](./reports/2026-W37.md) — prior successful-re-entry / preliminary-reserve window
- [`reports/2026-W36.md`](./reports/2026-W36.md) — prior natural-interruption window
- [`reports/2026-W34.md`](./reports/2026-W34.md) — prior ordinary continuity window
- [`reports/2026-W33.md`](./reports/2026-W33.md) — August testing/reload window
- [`reports/`](./reports/) — full weekly report series

Reports interpret recorded evidence. They do not replace source artifacts or canonical datasets.

---

# Prediction and Model-Error Layer

Primary files:

- [`data/model_error/WHAT_THIS_LAYER_IS.md`](./data/model_error/WHAT_THIS_LAYER_IS.md)
- [`data/model_error/README.md`](./data/model_error/README.md)
- [`data/model_error/model_error_gap_v1.csv`](./data/model_error/model_error_gap_v1.csv)
- [`data/model_error/record_043_closure.md`](./data/model_error/record_043_closure.md)
- [`data/model_error/udi_by_type_tracker.csv`](./data/model_error/udi_by_type_tracker.csv)
- [`data/model_error/calibration_events_log.md`](./data/model_error/calibration_events_log.md)
- [`data/model_error/historical/`](./data/model_error/historical/)

Evaluation methodology:

- [`methodology/prediction_evaluation.md`](./methodology/prediction_evaluation.md)
- [`docs/methodology/valid_prediction_criteria.md`](./docs/methodology/valid_prediction_criteria.md)
- [`docs/methodology/prediction_to_outcome_pipeline.md`](./docs/methodology/prediction_to_outcome_pipeline.md)

Registered plans:

- [`methodology/open_prediction_evaluation_plan_041_044.md`](./methodology/open_prediction_evaluation_plan_041_044.md)
- [`methodology/open_prediction_evaluation_plan_045.md`](./methodology/open_prediction_evaluation_plan_045.md)
- [`methodology/open_prediction_evaluation_plan_046.md`](./methodology/open_prediction_evaluation_plan_046.md)
- [`methodology/2026-11-snapshot-collection-plan.md`](./methodology/2026-11-snapshot-collection-plan.md) — pre-outcome November collection rules
- [`methodology/open_prediction_evaluation_plan_047_050.md`](./methodology/open_prediction_evaluation_plan_047_050.md) — four locked prospective November forecasts

The original 041–046 closures are preserved. Of the four prospectively registered November records, **049 closed / supported**, **050 closed / not supported**, and **047 and 048 remain open**. State concordance incorporates both physical outcomes; magnitude UDI is unchanged. See the [physical-source review](./snapshots/2026-11/physical-source-adjudication.md).

---

## UDI

UDI canonically means **Unobstructed Delta Index**.

Framework:

[`docs/methodology/UDI_framework_v1.md`](./docs/methodology/UDI_framework_v1.md)

Current reporting remains stratified across point/range UDI and state/trajectory concordance.

UDI is a prediction-calibration construct, not a biological score.

---

## Future Model-Error Schema

Design-only future semantic split:

[`docs/methodology/model_error_schema_v2.md`](./docs/methodology/model_error_schema_v2.md)

The future design separates:

```text
registration_status
```

from:

```text
model_calibration_scope
```

without rewriting the protected v1 record history.

---

# Governance and Methodology

Core governing documents:

- [`SYSTEM_OVERVIEW.md`](./SYSTEM_OVERVIEW.md)
- [`GOVERNANCE.md`](./GOVERNANCE.md)
- [`METHODOLOGY_AND_CONTROLS.md`](./METHODOLOGY_AND_CONTROLS.md)
- [`ASSUMPTIONS_AND_BOUNDARIES.md`](./ASSUMPTIONS_AND_BOUNDARIES.md)
- [`STRUCTURAL_PRINCIPLES.md`](./STRUCTURAL_PRINCIPLES.md)
- [`PHASE_MAP.md`](./PHASE_MAP.md)
- [`PHASE_DECLARATION_CRITERIA.md`](./PHASE_DECLARATION_CRITERIA.md)
- [`STATE_TRANSITIONS.md`](./STATE_TRANSITIONS.md)
- [`RISK_MANAGEMENT.md`](./RISK_MANAGEMENT.md)
- [`VERSIONING.md`](./VERSIONING.md)
- [`methodology/data-collection.md`](./methodology/data-collection.md)
- [`methodology/anonymization.md`](./methodology/anonymization.md)

---

# AI-Assistance Transparency

Disclosure:

[`docs/AI_ASSISTANCE.md`](./docs/AI_ASSISTANCE.md)

AI may assist with source-backed structuring, drafting, analysis, validation code, audits, and formally governed prediction generation.

AI is not a source-evidence class and cannot override the archive's source hierarchy.

---

# Validation and CI

Validation guide:

[`tools/README.md`](./tools/README.md)

Core validator:

[`tools/validate_repository.py`](./tools/validate_repository.py)

Machine-readable validator:

[`tools/validate_machine_readable.py`](./tools/validate_machine_readable.py)

Latest weekly rollover validator:

[`tools/validate_weekly_rollover.py`](./tools/validate_weekly_rollover.py)

August snapshot cross-layer validator:

[`tools/validate_august_snapshot.py`](./tools/validate_august_snapshot.py)

Post-release coherence validator:

[`tools/validate_coherence.py`](./tools/validate_coherence.py)

GitHub Actions workflow:

[`.github/workflows/validate.yml`](./.github/workflows/validate.yml)

All current validators run on pushes to `main` and on pull requests.

Broader verification documentation:

[`VERIFICATION.md`](./VERIFICATION.md)

Formal audits:

[`docs/audits/`](./docs/audits/)

---

# Schema Layer

- [`schemas/README.md`](./schemas/README.md)
- [`schemas/machine-readable-layer-v1.md`](./schemas/machine-readable-layer-v1.md)
- [`schemas/weekly-report-template.md`](./schemas/weekly-report-template.md)
- [`schemas/experiment-template.md`](./schemas/experiment-template.md)
- [`schemas/metrics-dictionary.md`](./schemas/metrics-dictionary.md)

---

# Protocol and Experiment History

- [`protocols/supplementation-architecture-2026-09-18.md`](./protocols/supplementation-architecture-2026-09-18.md) — active supplementation protocol-context boundary; effective 2026-09-18, disclosed 2026-09-22
- [`protocols/hybrid-expansion-phase-v2.md`](./protocols/hybrid-expansion-phase-v2.md) — historical / superseded expansion proposal
- [`protocols/`](./protocols/)
- [`experiments/`](./experiments/)

Presence in the repository does not imply current exposure. Active/historical status must be established from current state and the applicable document.

---

# Dashboards and Derived Views

- [`dashboards/`](./dashboards/)
- [`LATEST.md`](./LATEST.md)

Derived views compress lower-level evidence and cannot strengthen claims beyond their sources.

---

# Release and Archive Metadata

- [`CITATION.cff`](./CITATION.cff)
- [`CODEMETA.json`](./CODEMETA.json)
- [`VERSIONING.md`](./VERSIONING.md)
- [`CHANGELOG.md`](./CHANGELOG.md)
- [`docs/archive/CHANGELOG_ARCHIVE.md`](./docs/archive/CHANGELOG_ARCHIVE.md)
- [`LICENSE.md`](./LICENSE.md)

Current DOI-bearing release:

```text
v1.1.0
```

Live `main` contains later unreleased work.

---

# Recommended Reading Flows

## First Contact

```text
README
  ↓
choose one next step by goal:
START_HERE | LATEST | DATA_COVERAGE | OBSERVER_QUICKSTART | INDEX
```

The orientation documents are alternatives with distinct jobs, not a mandatory chain.

## Data Inspection

```text
DATA_COVERAGE
→ machine-readable schema
→ core CSVs
→ source provenance / source exports
→ DATA_QUALITY_NOTES
→ relevant report
```

## Prediction Review

```text
model_error_gap_v1.csv
→ applicable registered evaluation plan
→ source evidence
→ closure record
→ UDI / concordance layer
```

## Verification

```text
tools/README.md
→ VERIFICATION.md
→ run the current applicable validators
→ review warnings / errors
→ human semantic review
→ formal audit when required
```

The full live validator inventory is maintained in `tools/README.md` rather than duplicated in this navigation flow.

---

# Correction Path

```text
Preserve current state
→ locate strongest source
→ classify discrepancy
→ document finding
→ make only source-supported correction
→ preserve Git history
→ rerun validation
→ review dependent summaries
```

Relevant files:

- [`GOVERNANCE.md`](./GOVERNANCE.md)
- [`methodology/data-collection.md`](./methodology/data-collection.md)
- [`data/DATA_QUALITY_NOTES.md`](./data/DATA_QUALITY_NOTES.md)
- [`CHANGELOG.md`](./CHANGELOG.md)

---

# Archive Standard

The repository aims to preserve:

- continuity
- source traceability
- machine readability
- explicit uncertainty
- source-backed correction
- prediction accountability
- fixed outcome boundaries
- reproducible mechanical validation
- retrospective phase governance
- separation of source, data, interpretation, and model layers

No claim extends beyond the recorded single-subject archive without separate evidence.
