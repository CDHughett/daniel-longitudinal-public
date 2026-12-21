# LATEST — Executive System State

Daniel Longitudinal Study  
Public Archive Status Dashboard

Current published release: `v1.1.0`  
Version DOI: https://doi.org/10.5281/zenodo.22759132  
All-versions DOI: https://doi.org/10.5281/zenodo.20815611

> Week labels follow the repository’s internal reporting index rather than strict ISO calendar weeks. See [`docs/WEEK_INDEXING.md`](docs/WEEK_INDEXING.md).

---

## Current State

**Plain-language summary:** W50 completed the second strength and structural expansion week: seven B1 sessions (400 minutes, including 15 running minutes), six LI sessions (305 minutes), and one scheduled LI rest. Familiar execution and reported movement control remained available, but average overnight sleep and both HRV series were lower. W51 observes the current running dose before any conditional duration development. Formal Phase 2D remains undeclared.

Formal archive labels and governance state:

- **Phase:** Phase 2 — Load Integration
- **Weekly operating posture:** Running development with the strength reference held
- **Broader Phase 2 substate:** Consolidation / lock-in observation
- **Active window:** 2026-W51
- **Prior window:** 2026-W50 closed
- **Installed architecture:** B1 + Load Integration, with progression, standard, reduced-load and rest roles kept distinct
- **Supplementation context:** The 2026-09-18 simplification remains background without causal attribution. See [`protocols/supplementation-architecture-2026-09-18.md`](protocols/supplementation-architecture-2026-09-18.md)
- **System posture:** W51 uses the established walking anchor, standardized five-minute runs and familiar strength work as references. Log actual running dose, strength departures and local and overnight recovery separately. The device-week intake is independent.
- **Behavioral posture:** W50 recorded 7 B1 and 6 LI sessions / 705 formal minutes; 15 running minutes sit inside B1 and Dec 18 has no completed LI.
- **Recovery posture:** W50 mean sleep 7h40m (4/7 at 460 minutes or above), daily HRV 60.7 ms, overnight HRV 61.6 ms, resting HR 47.0 bpm, daily average HR 62.7 bpm and sleeping HR 48.3 bpm.
- **Bodyweight/intake posture:** Seven morning weights averaged 229.8 lb (229.0–230.8); clearance-conditioned weights are separate.
- **Reserve/progression posture:** The two-week expansion is complete; reported repeatability at the current running dose does not establish longer-duration tolerance.

- **Model-error posture:** Records 041–046, 049 and 050 are closed; 043 remains not supported. **047 and 048** remain open with their original forecasts locked
- **Data-quality posture:** DQ-011 still open on the 2026-09-08 resting-heart-rate source; other source differences not silently corrected
- **Formal Phase 2D declaration:** None
- **August snapshot:** Physical and molecular sources archived/reconciled; Model Error 043 adjudication complete

The weekly operating posture reflects **W51 Active**. The wider Phase 2 substate remains **Consolidation / lock-in observation**; formal Phase 2D is undeclared.

**Additional contextual observation — December 3, 2026:** The operator-reported X suspension interrupted informal public telemetry. The [W48 amendment](reports/2026-W48.md#dated-contextual-amendment-2026-12-03-resource-allocation-pivot), [historical baseline](docs/methodology/2026-12-03-digital-exposure-transition.md) and [mixed device-week follow-up](docs/methodology/2026-12-07-resource-allocation-pivot-initial-followup.md) remain intact. A [dated early checkpoint and W49 follow-up](docs/methodology/2026-12-14-resource-allocation-pivot-w49-checkpoint.md) records actual sleep observations; the [separate December 6–12 device intake](docs/methodology/2026-12-14-first-full-post-transition-device-week.md) records a 6h 03m/day headline, 43 minutes of X and higher YouTube duration than the mixed week. X totals came from two follow-up screenshots. Neither HRV changes nor longer sleep are ascribed to the pivot. See [TELEMETRY.md](TELEMETRY.md).

Definitions: [`docs/CONCEPTS.md`](docs/CONCEPTS.md). Coverage: [`data/DATA_COVERAGE.md`](data/DATA_COVERAGE.md).

---


## Week 50 Closeout

Observation window: **2026-12-14 through 2026-12-20**.

- **7 B1 / 400 formal minutes / 22.76 logged miles**, including 15 minutes of running.
- **6 LI / 305 formal minutes**, excluding the scheduled Dec 18 LI rest and separate hip mobility. **705 formal minutes / 13 sessions**.
- Morning mass **229.8 lb**, daily / overnight HRV **60.7 / 61.6 ms**, mean sleep **7h40m**. Immediate function remained available while average recovery measures were less favorable.

Closed report: [W50](reports/2026-W50.md). Prior reference: [W49](reports/2026-W49.md).

---

## Week 51 Operating Posture

Active window: **2026-12-21 through 2026-12-27**.

**Open question:** Does the current running dose remain repeatable around familiar strength work before a conditional duration increase is considered?

Active report: [W51](reports/2026-W51.md). No W51 outcome is assigned.

---

## Model-Error State

| Record | Status |
|---|---|
| 041 | Closed / supported |
| 042 | Closed / not supported — continued adaptation |
| 043 | **Closed / not supported — overall improvement not met / over** |
| 044 | Closed / not supported — narrow snapshot-directed governance deviation |
| 045 | Closed / supported |
| 046 | Closed / failed_autonomic_recompression |
| 047 | **Open** — DunedinPACE 0.76 (point) |
| 048 | **Open** — SymphonyAge 40.0–44.0 years (range) |
| 049 | **Closed / supported**: DEXA 33.5 lb fat and 184 lb lean meet both locked thresholds |
| 050 | **Closed / not supported**: provider reports 49 mL/kg/min versus ≥52.0 |

The four November forecasts were registered **2026-10-19 before outcome access**. The actual/error fields of 047 and 048 remain blank. Their [collection-governance plan](methodology/2026-11-snapshot-collection-plan.md) and [prospectively locked evaluation plan](methodology/open_prediction_evaluation_plan_047_050.md) govern source comparability, failure and missingness; planned collection does not imply test completion. [Separate physical-source review](snapshots/2026-11/physical-source-adjudication.md): state concordance is 12/16 after both physical closures; magnitude UDI is unchanged.

Record 043’s criterion-level adjudication is preserved in [`data/model_error/record_043_closure.md`](data/model_error/record_043_closure.md).

Fixed scoring windows remain fixed. Later evidence does not retroactively rescue a failed prediction or reopen a closed record.

---

## Current Verification and Provenance

- read-only core repository validator active
- read-only machine-readable semantic validator active
- latest weekly rollover validator active
- read-only August snapshot cross-layer validator active
- post-release coherence validator active
- GitHub Actions runs all current validators on pushes to `main` and pull requests
- historical training prefix through 2026-08-30 remains protected at 325 sessions while later governed rows append
- exact retained private-source hashes are registered only when the exact bytes are available
- `Daniel_Dataset_v1.44` is registered with exact retained size 477,946 bytes and SHA-256 `e5ab2554334a1b468daaaf2a0fea8e1e7e242d199c4074ea4a63748df01c60d5`; prior sources remain registered and private workbooks/narratives are not published.
- public daily biomarkers and canonical sleep contain 315 continuous rows through 2026-12-20
- public training contains 513 completed-session rows through 2026-12-20
- public context index contains 66 bounded events through 2026-12-20
- August TruDiagnostic provider artifacts remain registered in the August checksum manifest
- four November physical artifacts retain their separate SHA-256 manifest; the November DEXA and VO₂ evidence supports separate 049 and 050 closures; molecular intake remains pending
- the August provider-header versus contemporaneous collection-record distinction remains preserved in [`data/source_provenance/2026-08-trudiagnostic-reconciliation.md`](data/source_provenance/2026-08-trudiagnostic-reconciliation.md)

Verification guide: [`VERIFICATION.md`](VERIFICATION.md)  
Private-source provenance: [`data/source_provenance/`](data/source_provenance/)  
Current coverage: [`data/DATA_COVERAGE.md`](data/DATA_COVERAGE.md)

---

## Fast Navigation

- [`README.md`](README.md) — archive overview
- [`docs/START_HERE.md`](docs/START_HERE.md) — first-contact orientation
- [`reports/2026-W51.md`](reports/2026-W51.md) — active week
- [`reports/2026-W50.md`](reports/2026-W50.md) — most recent closed week
- [`reports/2026-W48.md`](reports/2026-W48.md) — preceding preparatory workup
- [`reports/2026-W47.md`](reports/2026-W47.md) — preceding closed week
- [`INDEX.md`](INDEX.md) — complete repository map

W51 uses the established walking anchor, standardized five-minute runs and familiar strength work as references. Log actual running dose, strength departures and local and overnight recovery separately. The device-week intake is independent. Phase 2D remains undeclared.
