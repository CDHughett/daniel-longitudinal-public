# START HERE

This is the 5-minute orientation for the Daniel Longitudinal Study.

---

## In One Sentence

This is a governed, DOI-preserved, single-subject longitudinal observational archive documenting one human system across time through source artifacts, machine-readable data, retrospective interpretation, and prospectively registered prediction review.

---

## A Worked Example: One Visit, Two Outcomes

Before the November 16 tests, the study recorded two separate predictions:

| Record | Threshold set before testing | Provider result | Score |
| --- | --- | --- | --- |
| 049, DEXA | Fat mass ≤36 lb **and** lean mass ≥183 lb | 33.5 lb fat; 184 lb lean | Supported |
| 050, walking VO₂max test | Relative VO₂max ≥52 mL/kg/min | 49 mL/kg/min | Not supported |

Both results stay in the archive. The DEXA hit does not rescue the VO₂max miss, and neither score by itself establishes why the result changed. Compare the [locked criteria](https://github.com/CDHughett/daniel-longitudinal-public/blob/36936f042e2a37a011efe18e7ffda7fc2ee3c22a/methodology/open_prediction_evaluation_plan_047_050.md) with the [source adjudication](../snapshots/2026-11/physical-source-adjudication.md).

- **Reproduce the published snapshot:** start with the [frozen v1.1.0 release notes](./releases/v1.1.0.md), which identify the exact release commit and version DOI. The September snapshot predates these November outcomes.
- **Inspect the current study:** start with [LATEST](../LATEST.md) and the [current coverage table](../data/DATA_COVERAGE.md).

---

## What This Is

- a public longitudinal archive
- a single-subject observational record
- a versioned evidence structure
- a machine-readable longitudinal data layer
- a retrospective interpretation system
- a prediction-audit and calibration record
- a governed archive of repeated measurement, observation, correction, and review

## What This Is Not

- not a protocol recommendation
- not a coaching product
- not a clinical study
- not a universal longevity claim
- not a theory-first archive
- not proof that one intervention caused every observed change

---

## What To Read Next

If you arrived here from the repository README, you do not need to read the README again.

Use the next document according to your goal:

1. [`LATEST.md`](../LATEST.md) — current system state
2. [`data/DATA_COVERAGE.md`](../data/DATA_COVERAGE.md) — what is and is not publicly structured
3. [`docs/OBSERVER_QUICKSTART.md`](./OBSERVER_QUICKSTART.md) — short skeptical inspection route
4. [`docs/CONCEPTS.md`](./CONCEPTS.md) — terminology when a label is unfamiliar
5. [`INDEX.md`](../INDEX.md) — complete repository map

If you landed on this file directly and want the broader repository overview first, use [`README.md`](../README.md).

---

## How The Current State Labels Fit Together

The archive uses several state labels at different levels. They are not competing phase names.

```text
declared phase
Phase 2 — Load Integration
        ↓
broader operating substate
Consolidation / lock-in observation
        ↓
weekly operating posture
Conditional running duration development with the strength reference held
        ↓
session-level observations
actual familiar B1/LI, separable post-B1 running, next-day recovery and lumbar response
```

In plain language:

- the **phase** is the largest declared operating architecture
- the **broader substate** describes how that phase is currently being expressed over a longer window
- the **weekly operating posture** is the narrower question being watched right now
- **session-level observations** describe what happened in particular sessions or contexts

Evidence at a lower level does not automatically promote the level above it. [W51](../reports/2026-W51.md) completed the running reference week with retained immediate execution and varied individual recovery. [Active W52](../reports/2026-W52.md) observes conditional duration development around familiar strength work without presuming progression or a phase change.

Recurring terms are defined in [`docs/CONCEPTS.md`](./CONCEPTS.md).

---

## Machine-Readable Core

The current aligned structured layer includes:

- [`data/daily_biomarkers_v1.csv`](../data/daily_biomarkers_v1.csv)
- [`data/sleep_longitudinal_v1.csv`](../data/sleep_longitudinal_v1.csv)
- [`data/training_blocks_v1.csv`](../data/training_blocks_v1.csv)
- [`data/context_events_v1.csv`](../data/context_events_v1.csv)

Live row counts and coverage endpoints are maintained in [`data/DATA_COVERAGE.md`](../data/DATA_COVERAGE.md).

Schema: [`schemas/machine-readable-layer-v1.md`](../schemas/machine-readable-layer-v1.md)
Private-source provenance: [`data/source_provenance/`](../data/source_provenance/)

---

## Where The Evidence Lives

- [`snapshots`](../snapshots/) — primary testing and measurement artifacts
- [`data`](../data/) — curated machine-readable longitudinal datasets
- [`data/source_exports`](../data/source_exports/) — byte-preserved provider/device exports
- [`data/source_provenance`](../data/source_provenance/) — private-source provenance without publishing private workbooks
- [`reports`](../reports/) — active collection and closed retrospective interpretation
- [`data/model_error`](../data/model_error/) — prediction versus observed-outcome review
- [`docs`](./) and [`methodology`](../methodology/) — governance, methodology, concepts, observer guidance, and audits

Artifacts and source evidence precede interpretation.

Structured datasets organize evidence; they do not silently override stronger verified sources.

---

## How Claims Are Limited

No claim extends beyond the recorded single-subject archive without separate evidence.

The repository does not claim laboratory-grade control, population-level efficacy, or universal transferability.

Missingness remains visible. Unfavorable evidence remains visible. Source-backed corrections remain traceable. Closed predictions remain closed.

---

## Verification

The repository maintains a current read-only validation suite under [`tools/README.md`](../tools/README.md).

GitHub Actions runs the current suite on pushes to `main` and on pull requests.

For validator roles, local execution, scope, and limitations, see [`VERIFICATION.md`](../VERIFICATION.md).

---

## AI Assistance

AI may assist with repository maintenance, structuring, code, analysis, and formally governed prediction work, but AI output is not a source-evidence class and cannot override the archive's source hierarchy.

Disclosure:

[`docs/AI_ASSISTANCE.md`](./AI_ASSISTANCE.md)

---

## Deeper Paths

The first five-minute orientation ends here. Choose a deeper route only if it matches your goal:

- [`docs/OBSERVER_QUICKSTART.md`](./OBSERVER_QUICKSTART.md) — shortest technical audit route
- [`docs/NEWCOMER_PATH.md`](./NEWCOMER_PATH.md) — optional extended learning path
- [`docs/FOR_OBSERVERS.md`](./FOR_OBSERVERS.md) — skeptical-review reference and checklist
- [`INDEX.md`](../INDEX.md) — exhaustive navigation

These documents have different jobs; they are not intended to be read sequentially as mandatory prerequisites.

---

## Public Posture

Traceable.
Conservative.
Machine-readable.
Auditable.
Longitudinal.
Artifact-first.
