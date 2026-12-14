# LATEST — Executive System State

Daniel Longitudinal Study  
Public Archive Status Dashboard

Current published release: `v1.1.0`  
Version DOI: https://doi.org/10.5281/zenodo.22759132  
All-versions DOI: https://doi.org/10.5281/zenodo.20815611

> Week labels follow the repository’s internal reporting index rather than strict ISO calendar weeks. See [`docs/WEEK_INDEXING.md`](docs/WEEK_INDEXING.md).

---

## Current State

**Plain-language summary:** W49 closed after one reported week of the expanded strength and structural workup: seven B1 sessions (400 minutes including 15 running minutes), six LI sessions (325 minutes), and one scheduled LI rest. Sleep length increased and the daily and overnight HRV averages were modestly lower. W50 tests repeatability of the existing block, without assuming adaptation, a causal effect of the resource-allocation pivot, or a new phase.

Formal archive labels and governance state:

- **Phase:** Phase 2 — Load Integration
- **Weekly operating posture:** Repeatability of strength and structural expansion
- **Broader Phase 2 substate:** Consolidation / lock-in observation
- **Active window:** 2026-W50
- **Prior window:** 2026-W49 closed
- **Installed architecture:** B1 + Load Integration, with progression, standard, reduced-load and rest roles kept distinct
- **Supplementation context:** The 2026-09-18 simplification remains background without causal attribution. See [`protocols/supplementation-architecture-2026-09-18.md`](protocols/supplementation-architecture-2026-09-18.md)
- **System posture:** W50 repeats the existing strength and structural expansion block, retaining the B1 and running reference and scheduled LI recovery. Report actual exposure and local/delayed response before selecting the next progression. The device-week intake remains separate.
- **Behavioral posture:** W49 recorded 7 B1 and 6 LI sessions / 725 formal minutes, with the 3 running segments included within B1 and no completed LI on Dec 11.
- **Recovery posture:** W49 mean sleep 7h54m (7/7 met the 460-minute reference), daily HRV 65.4 ms, overnight HRV 65.9 ms, resting HR 46.4 bpm, daily average HR 61.4 bpm and sleeping HR 47.9 bpm. Longer sleep coexisted with mixed autonomic changes.
- **Bodyweight/intake posture:** Seven waking weights averaged 229.1 lb (228.6–230.0). Do not pool clearance-conditioned mass with waking measurements or infer composition.
- **Reserve/progression posture:** One broader LI week was completed with familiar aerobic execution. Reported local movement and fatigue findings justify another comparable observation week, not escalation by default.

- **Model-error posture:** Records 041–046, 049 and 050 are closed; 043 remains not supported. **047 and 048** remain open with their original forecasts locked
- **Data-quality posture:** DQ-011 still open on the 2026-09-08 resting-heart-rate source; other source differences not silently corrected
- **Formal Phase 2D declaration:** None
- **August snapshot:** Physical and molecular sources archived/reconciled; Model Error 043 adjudication complete

The weekly operating posture reflects **W50 Active**. The wider Phase 2 substate remains **Consolidation / lock-in observation**; formal Phase 2D is undeclared.

**Additional contextual observation — December 3, 2026:** The operator-reported X suspension interrupted informal public telemetry. The [W48 amendment](reports/2026-W48.md#dated-contextual-amendment-2026-12-03-resource-allocation-pivot), [historical baseline](docs/methodology/2026-12-03-digital-exposure-transition.md) and [mixed device-week follow-up](docs/methodology/2026-12-07-resource-allocation-pivot-initial-followup.md) remain intact. A [dated early checkpoint and W49 follow-up](docs/methodology/2026-12-14-resource-allocation-pivot-w49-checkpoint.md) records actual sleep observations; the [separate December 6–12 device intake](docs/methodology/2026-12-14-first-full-post-transition-device-week.md) records a 6h 03m/day headline, 43 minutes of X and higher YouTube duration than the mixed week. X totals came from two follow-up screenshots. Neither HRV changes nor longer sleep are ascribed to the pivot. See [TELEMETRY.md](TELEMETRY.md).

Definitions: [`docs/CONCEPTS.md`](docs/CONCEPTS.md). Coverage: [`data/DATA_COVERAGE.md`](data/DATA_COVERAGE.md).

---


## Week 49 Closeout

Observation window: **2026-12-07 through 2026-12-13**.

- **7 B1 / 400 formal minutes / 22.76 logged miles**. Includes 385 walking minutes and 15 supplemental running minutes.
- **6 LI / 325 formal minutes**; scheduled Dec 11 LI rest excluded. **725 formal minutes / 13 sessions**.
- Waking bodyweight **229.1 lb**; daily / overnight HRV **65.4 / 65.9 ms**; mean sleep **7h54m**. More sleep coexisted with mixed recovery signals. First week of the expanded resistance workup completed with familiar immediate aerobic execution.

Closed report: [W49](reports/2026-W49.md). Prior reference: [W48](reports/2026-W48.md).

---

## Week 50 Operating Posture

Active window: **2026-12-14 through 2026-12-20**.

**Open question:** Can the broader strength and structural loading be repeated with retained aerobic execution, manageable local responses, and continued recovery opportunity? No W50 outcome is assigned.

Active report: [W50](reports/2026-W50.md). The [separate November adjudication](snapshots/2026-11/physical-source-adjudication.md) is unchanged by this weekly rollover.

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
- `Daniel_Dataset_v1.43` is registered with exact retained size 379,436 bytes and SHA-256 `6941f2c9e4eb0671ae162d2911887ae7c035f3fdda123a86cf7399b73b3428c9`; prior source registrations are retained and private workbooks/operator narratives are not published.
- public daily biomarkers and canonical sleep contain 308 continuous rows through 2026-12-13
- public training contains 500 completed-session rows through 2026-12-13
- public context index contains 65 bounded events through 2026-12-13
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
- [`reports/2026-W50.md`](reports/2026-W50.md) — active week
- [`reports/2026-W49.md`](reports/2026-W49.md) — most recent closed week
- [`reports/2026-W48.md`](reports/2026-W48.md) — preceding preparatory workup
- [`reports/2026-W47.md`](reports/2026-W47.md) — preceding closed week
- [`INDEX.md`](INDEX.md) — complete repository map

W50 repeats the existing strength and structural expansion block, retaining the B1 and running reference and scheduled LI recovery. Report actual exposure and local/delayed response before selecting the next progression. The device-week intake remains separate. Phase 2D remains undeclared.
