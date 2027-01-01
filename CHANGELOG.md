# Changelog

All notable changes to the Daniel Longitudinal Study public archive are documented here.

Detailed historical entries preceding the v1.1.0 release-candidate freeze are preserved in:

- [`docs/archive/CHANGELOG_PRE_V1.1.0.txt`](docs/archive/CHANGELOG_PRE_V1.1.0.txt)
- [`docs/archive/CHANGELOG_ARCHIVE.md`](docs/archive/CHANGELOG_ARCHIVE.md)

Biological interpretation belongs in `/reports`. This file records release-level repository, dataset, methodology, governance, privacy, validation, and archive-integrity changes.

---

## [Unreleased]

### December 31 resource allocation review

- Added the [Batch 6 retrospective](reports/2026-12-31-resource-allocation-pivot.md) and [supporting evidence](docs/methodology/2026-12-31-resource-allocation-sources.md) for the December 3 observation plan. Recorded the 21-day app, 14-day phone, 28-day daily and 27- and 28-night comparisons separately.
- Identified the interim workbook coverage and two review copies with different file identities but matching checked fields. Preserved the original manifest, public CSV coverage through December 27, W52 active status, phase, predictions and release metadata.

### December 28 semantic validation and pre-merge artifact screen

- Hardened the read-only validators: reject populated malformed/nonfinite numerics, require public source locators to resolve to the original manifest coverage and target, preserve explicitly unavailable/partial weekly metrics, and reject known private spreadsheet/workbook filenames before required PR validation passes. Added regression fixtures without altering source data.
- Pinned the newcomer links to the October 19 original prediction-plan commit. [Post-rollover audit](docs/audits/2026-12-28-semantic-guardrails-audit.md) records the tested failure modes and residual limits. No source rows, prediction scores, phase status, historical artifacts, release or DOI change.

### December 28 W51 closeout / W52 rollover

- Registered the exact retained private v1.45 workbook, appended seven daily and seven canonical sleep rows, thirteen completed sessions, one bounded context event and one private-source registration. Historical CSV prefixes are unchanged. Coverage through Dec 27: 322 daily and sleep rows each, 526 completed sessions and 67 context events.
- [Closed W51](reports/2026-W51.md) at 695 formal minutes, including 15 running minutes counted inside B1; excluded the separate nap, scheduled LI rest and supplemental hip isolation holds from their respective formal totals. [Opened W52](reports/2026-W52.md) for Dec 28–Jan 3 without outcomes; the internal 2027-W01 begins Jan 4. [Source and rollover audit](docs/audits/2026-12-28-w51-w52-post-weekly-rollover-audit.md).
- Private workbook, full narrative and raw phone material stay unpublished. No phase declaration, prediction, frozen artifact or release/DOI change.

### December 21 W50 closeout / W51 rollover

- Registered the exact retained private v1.44 workbook. Appended seven daily and canonical sleep rows each, thirteen completed sessions and one bounded context event. The original historical CSV bytes are preserved. Live coverage through Dec 20: 315 daily and sleep rows each, 513 completed sessions, 66 context events.
- [Closed W50](reports/2026-W50.md) at 705 formal minutes with 15 running minutes counted inside B1. [Opened W51](reports/2026-W51.md) without outcomes. [Source and rollover audit](docs/audits/2026-12-21-w50-w51-post-weekly-rollover-audit.md).
- Private workbook, full narrative and raw phone evidence stay unpublished. No phase change, prediction change, frozen artifact or release/DOI change.

### December 14 first full device-week X follow-up

- Two further Digital Wellbeing screens supply X app use for Dec 6–12: 43 minutes, 39 opens and zero notifications. Added verified source fingerprints and revised the [device-week totals and comparisons](docs/methodology/2026-12-14-first-full-post-transition-device-week.md). No inference about recovered time, purpose of use or physiology; structured study data and week lifecycle unchanged.

### December 14 W49 closeout / W50 rollover

- Registered the exact retained private v1.43 workbook; appended seven daily and seven canonical sleep rows, thirteen completed training sessions, and one bounded context event without replacing historical rows. Public structured coverage reaches December 13 (308 daily/sleep each, 500 training, 65 context events). Scheduled Dec 11 LI rest is not a session.
- [Closed W49](reports/2026-W49.md) and [opened W50](reports/2026-W50.md) on the existing block’s second observation week. W49: 400 B1 minutes with 15 minutes running within B1, 325 LI minutes, 725 combined; mean sleep 7h54m and mixed recovery. W49’s prospective text remains historical.
- [Logged the early wake comparison](docs/methodology/2026-12-14-resource-allocation-pivot-w49-checkpoint.md) alongside a [separate Dec 6–12 phone source intake](docs/methodology/2026-12-14-first-full-post-transition-device-week.md). Nine supplied-file identities were hashed; no X zero, exact daily counts or task-level attribution were inferred. Original source bytes, full private narrative, November scoring/locks, phase state, prior audits, tag, release and DOIs unchanged.

### December 10 VO₂ adjudication follow-up

- Closed Model Error 050 as not supported: the authenticated November provider report shows 49 mL/kg/min versus the locked ≥52.0 condition. The participant confirmed completion, same protocol as August, and direct observation of the same-visit DEXA weight entered into the VO₂ system. The review records the evidence roles and remaining measurement limitations.
- Protected the scored fields and updated the final November state concordance to 12/16. The previous 049 closure and the original locked registrations (including still-open 047–048), source binaries, weekly records, magnitude UDI and published release remain unchanged.

### December 10 November physical-source adjudication

- Published a limited [source-adjudication record](snapshots/2026-11/physical-source-adjudication.md) and a DEXA-only partial snapshot row. Closed Model Error 049 as supported under the original rule; 050 remains open despite the observed provider VO₂ number because method and validity checks are incomplete. The molecular records 047–048 remain open.
- Updated the validator to protect 049's scored fields and preserve all four original registrations; state concordance is now 12/15. Magnitude UDI, weekly records, prior snapshot rows, artifact bytes, frozen evaluation plan and published release are unchanged.

### December 7 W48/W49 rollover — Batches 1–3 on isolated branch; independent audit pending

- Registered exact retained private `Daniel_Dataset_v1.42` (November 30–December 6; 374,567 bytes; SHA-256 `bab3bac07f9b22a745e0d27f6ad94f625351099de474733c3f4bed37c3878ef7`) without publishing the workbook or full December Week 43 Operator Narrative. Mixed date representations, dedicated daily versus note HR/temperature differences, activity-energy discrepancy, estimated sleep fields and confirmed December 3 false-positive nap exclusion remain bounded.
- Appended **7 daily biomarkers, 7 canonical sleep, 13 completed B1/LI sessions, 2 bounded context events** and one private-source registration with all five historical CSV byte prefixes preserved. Proposed live totals: **301 daily and sleep rows, 487 completed training sessions, 64 bounded events**, through December 6. Scheduled December 4 LI rest excluded from completed sessions; pivot event `2026-12-03-01` and recovery event `2026-12-04-01` classify bounded ordinary function only.
- Closed W48 as **preparatory-load reproducibility with variable recovery and emerging unilateral control**, preserving original prospective content and December 3 amendment except the report status header. Seven B1 (405 minutes / 23.04 approximate logged miles, including 15 running minutes), six LI (270 minutes), **675 formal minutes / 13 sessions**; the two-cycle reference totals 1,345 minutes. Waking mass 227.9 lb, structured daily HRV 66.1 ms, overnight HRV 66.9 ms, canonical sleep 7h29m. Five incidental walking minutes, variable late-week recovery and subjective unilateral control improvement retained without causal attribution.
- Initialized W49 **Active** December 7–13 with `Recovery-informed preparatory progression and resource-allocation follow-up` on its opening calendar date; no outcome assigned or preregistration claimed. Synchronized README, LATEST, INDEX, START_HERE, CONCEPTS, OBSERVER_QUICKSTART, NEWCOMER_PATH, DATA_COVERAGE and CHANGELOG. The intended two-week measured-development interval does not authorize specific unconfirmed load changes.
- **Historical integration reconciliation:** December 3 Resource Allocation Pivot PR [#39](https://github.com/CDHughett/daniel-longitudinal-public/pull/39) merged at `078fc2b064be1edbd30372cbed87c5f3f87259fe`; [repository validation](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/47139311731) and [Unreleased package verification](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/47139311694) succeeded on that production commit. The earlier contemporaneous pending entries are preserved. Completed transition-device-week intake and source identity registration remain separate Batch 5 work; December 10 and December 31 reviews retained.
- Prior Model Errors 041–046 closed, 047–050 open/locked/unscored, November physical-source privacy/admissibility and numerical integration and molecular intake pending, formal Phase 2D undeclared, DQ-011 preserved, existing validators and historical snapshot bytes unchanged; published v1.1.0 tag/release/DOIs unchanged. **Unreleased** maintenance only. Independent audit, integrated official validation, PR and production merge remain pending.

- **Batch 4 independent audit:** [December 7 W48/W49 integrated integrity audit](docs/audits/2026-12-07-w48-w49-post-weekly-rollover-audit.md) records exact historical CSV-prefix and source-derived checks, preserved report history, bounded privacy/governance review and the initial failed PR validator run. A narrow INDEX navigation-link correction (no data or validator change) was followed by all five official validators passing on corrected pre-audit head `2b24a35217be17753a0c49f7b6727d0a19543791` ([run 47846889412](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/47846889412)). Draft [PR #41](https://github.com/CDHughett/daniel-longitudinal-public/pull/41) was opened early to run CI, not to authorize merge; Batch 5 and final integrated validation/review remain pending.

- **Batch 5 initial digital follow-up:** [December 7 resource-allocation pivot follow-up](docs/methodology/2026-12-07-resource-allocation-pivot-initial-followup.md) registers nine exact supplied JPEG identities (247,158 bytes, images unpublished), completed Nov 29–Dec 5 mixed device-week totals, historical baseline comparisons, earlier partial-capture reconciliation and YouTube substitution evidence. No new structured event, schema, causal outcome or W49 result. Original comparison windows and review dates retained; historical wording preserved. Batch 4 audit-bearing head `7c2c836db515e291cfc6c4c5dded7d5c30dc7662` passed all five validators ([run 47847477321](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/47847477321)). Final integrated review/validation and owner merge approval remain pending on draft PR #41.

### December 3 resource allocation pivot — Batches 1–3 on isolated branch; audit pending

- Revised [`TELEMETRY.md`](TELEMETRY.md) and [`WHY_PUBLIC.md`](WHY_PUBLIC.md) to preserve the historical informal X telemetry function, record its inactive operational status following the operator-reported December 3 suspension, and clarify continuity of private contemporaneous capture and governed public reporting. No independent platform-enforcement verification or permanent account disposition is asserted.
- Added the [dated historical digital-exposure record](docs/methodology/2026-12-03-digital-exposure-transition.md): November 8–28 complete 21-day app summaries (X 84h56m, ChatGPT 51h36m, X notifications 23,579 and app opens 12,704), separately bounded partial intervals and screen-time coverage, source definitions and limitations, and exact uploaded-file identity for 15 privately retained/supplied JPEGs (416,174 bytes; SHA-256 per file). Source images are not published; no task-specific ChatGPT share or recovered-time measurement is asserted.
- Appended a [dated December 3 amendment to active W48](reports/2026-W48.md#dated-contextual-amendment-2026-12-03-resource-allocation-pivot) without replacing the original December 1 framing. Defined descriptive digital and physiological comparison windows, mixed-exposure and wake-date handling, source requirements, concurrent-exposure limitations and follow-up reviews; synchronized LATEST, INDEX and telemetry cross-references. No outcome or causal attribution is assigned.
- Deferred the bounded machine-readable context event until represented public coverage and admissible source/retrospective classification support it. No experiment registration, prediction change, phase declaration, training prescription change, CSV or schema change, snapshot alteration, or published v1.1.0 release/DOI change. Independent audit, official validation and PR integration remain pending; Unreleased documentation maintenance only.

### December 1 W47/W48 rollover — Batches 1–3 on isolated branch; independent audit pending

- Registered exact retained private `Daniel_Dataset_v1.41` (November 23–29; 369,420 bytes; SHA-256 `6ce4cfb35a2e82b3146e8bf2e9a580974c9f4017583d0c1880ca85045e3301a0`) without publishing the workbook or full Week 42 Operator Narrative. Mixed source dates, structured-versus-note HRV/mean-HR differences, Low REM confidence, estimated awake/awakening fields and the confirmed false-positive nap exclusion remain bounded.
- Appended **7 daily biomarkers, 7 canonical sleep, 13 completed B1/LI sessions, 3 bounded context events** and one private-source registration with all five historical CSV prefixes preserved. Proposed live totals: **294 daily and sleep rows, 474 completed training sessions, 62 bounded events**, all through November 29. Scheduled November 27 LI rest is not a completed session.
- Closed W47 as **preserved functional economy under structured concurrent expansion**, preserving its original prospective text except the status change. Seven B1 sessions (400 minutes / 22.58 approximate logged miles, including 15 running minutes inside B1), six LI (270 minutes) and **670 formal minutes / 13 sessions**. Waking mass 227.5 lb, structured daily HRV 66.1 ms, separate overnight HRV 69.4 ms, canonical sleep 7h19m; all seven nights below 460 minutes. Transient November 27 autonomic/body-mass deviation and unilateral control opportunity remain visible; no causal or durable adaptation claim.
- Initialized W48 **Active** November 30–December 6 with `Concurrent preparatory-load repeatability / recovery and mechanical continuity observation`, on December 1 after the window began, without assigning outcomes or asserting preregistration. Synchronized README, LATEST, INDEX, START_HERE, CONCEPTS, OBSERVER_QUICKSTART, NEWCOMER_PATH, DATA_COVERAGE and CHANGELOG.
- **Governance reconciliation:** [Issue #35](https://github.com/CDHughett/daniel-longitudinal-public/issues/35) was closed after the November 23 [ruleset verification](https://github.com/CDHughett/daniel-longitudinal-public/issues/35#issuecomment-7118908340). The [active Protect Main — Validation Required ruleset](https://github.com/CDHughett/daniel-longitudinal-public/rules/27950774) requires PRs and the GitHub Actions `validate` check with strict up-to-date policy, blocks deletion and non-fast-forward changes, and has no bypass actors. The earlier contemporaneous open-issue entry remains intact. Production validation and [Unreleased package verification](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/45301784447) passed on baseline `bea41d58d55eee0fc5334b601c4c4cd08c184b75`.
- Prior 041–046 closures, open/forecast-locked/unscored 047–050, separate November physical-source admissibility/transcription and molecular intake, undeclared Phase 2D, DQ-011, historical sleep warnings, existing validators, published v1.1.0 tag/release/DOIs and snapshot bytes/checksums remain unchanged. **Unreleased** maintenance only; independent audit and PR pending.

### November 23 completed-merge reconciliation and unreleased package identity

- **Finalized historical status, without rewriting contemporaneous entries:** November partial physical source-archive PR [#33](https://github.com/CDHughett/daniel-longitudinal-public/pull/33) merged at `cce04f350a70ef355f240a6005f130f9d3db9ff7`; W46 closed / W47 opened with exact v1.40 source registration through audited PR [#34](https://github.com/CDHughett/daniel-longitudinal-public/pull/34), merged at `f9788f01203ea40cc20d77c80693479ecf1d3aa8`. The [November 23 independent W46/W47 audit](docs/audits/2026-11-23-w46-w47-post-weekly-rollover-audit.md) and all five official validators passed on the final PR head; post-merge [repository validation](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/45290752601) and [package verification](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/45290752476) both passed on the production merge commit. The immediately following weekly-report-template correction PR [#36](https://github.com/CDHughett/daniel-longitudinal-public/pull/36) merged at `bba23544a084970d74e3177d27d79ac56affbb7d`, aligning its 12 required metric rows and note formats; [production validation](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/45301214936) and [package verification](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/45301214835) passed.
- **Current-main package identity clarified:** the automated post-commit verification archive is an **Unreleased, exact-commit** working-tree snapshot, **not** the immutable September 14, 2026 published `v1.1.0` release. Its generated ZIP, extraction prefix, artifact name, and metadata now identify the Unreleased source commit rather than prefixing a new current-main ZIP with the frozen `v1.1.0` identity. Checksums, file inventory, five repository validators, structured CSV checks and private-workbook screening remain part of the verification. The published Git tag, version/DOI metadata, formal release archive and historical release notes are unchanged.
- **Still open / outside this patch:** [main branch protection issue #35](https://github.com/CDHughett/daniel-longitudinal-public/issues/35) requires an administrator settings change. The prior November source-artifact content/admissibility boundary and the locked, unscored Model Errors 047–050 also remain separately governed; no biological outcomes or Phase 2D declaration are introduced.

### November 23 W46/W47 rollover — Batches 1–3 committed on isolated branch; independent audit pending

- Registered exact retained private `Daniel_Dataset_v1.40` (November 16–22; 367,540 bytes; SHA-256 `dd10f20a62df5bf18712f880059ca1b69f75fc64a5711c3a3db26cd733169e23`) without publishing the source workbook or complete Week 41 Operator Narrative. Mixed source dates and structured-versus-note HRV/step disagreements are retained as evidence-quality boundaries.
- Appended **7 daily biomarkers, 7 canonical sleep, 10 completed B1/LI, 2 bounded testing/running context events** and one private-source manifest entry with historical CSV byte prefixes preserved. Proposed live totals: **287 daily and sleep rows through Nov 22, 461 training sessions through Nov 22, 59 material context events most recently ending Nov 20**. Assessment-day placeholders were not counted as training sessions.
- Closed W46 as **controlled re-entry with selective expansion**, preserving the original prospective opening. After two assessment days, five paired training days provided **282 B1 treadmill minutes / 15.86 approximate logged miles** (275 familiar walking minutes plus seven running minutes *already inside B1*), **225 LI minutes**, and **507 formal minutes / 10 sessions**. Waking mass **227.0 lb**, structured daily HRV **64.6 ms**, separate overnight HRV **64.4 ms**, canonical sleep **7h17m**. Source discrepancies, wearable sleep-stage accuracy, training-load precision and delayed impact adaptation remain bounded.
- Opened W47 **Active** November 23–29 with `Post-assessment continuity / supplemental running-tolerance observation`, without prepopulating outcomes or requiring load progression. Synchronized README, LATEST, INDEX, START_HERE, CONCEPTS, OBSERVER_QUICKSTART, NEWCOMER_PATH, DATA_COVERAGE and CHANGELOG to the new weekly lifecycle and public coverage endpoints.
- Preserved the previously merged [November partial physical snapshot archive](snapshots/2026-11/2026-11%20Epoch.md); neither this weekly rollover nor checksum verification integrates November physical numerical values, unavailable molecular provider results, or prediction adjudication. Prior 041–046 Model Error closures remain protected; 047–050 remain open/locked/unscored. Phase 2 consolidation and undeclared 2D, DQ-011, historic sleep warnings and frozen published `v1.1.0` tag/release commit/DOIs remain unchanged. **Unreleased** maintenance only.
- **Validation:** independent Batch 4 audit, final exact-head CI, PR review and post-merge verification remain separate gates; this entry does not preclaim final audit success or production merge.

### November 17 W45/W46 rollover — Batches 1–3 on isolated branch; independent audit / PR pending

- Registered exact retained private `Daniel_Dataset_v1.39` (November 9–15; 371,613 bytes; SHA-256 `66272d40a250a674e3cd78bf7ee23ac40b3520ab9562fba371cf9cbd2a28622c`) while keeping its bytes and full private operator narrative outside public GitHub.
- Appended seven Daily Biomarkers, seven canonical sleep, twelve completed B1/LI, one material November 14–15 schedule-shift event and one manifest row. Historic CSV byte prefixes are retained. New public totals: **280 daily / 280 sleep through Nov 15, 451 completed training through Nov 14, and 57 context events through Nov 15**. Planned Nov 15 rest is not a completed session.
- W45's original prospective opening remains; the appended retrospective closes as **controlled restraint**, with five familiar paired days, one reduced pair and one planned rest, **330 B1 + 260 LI = 590 formal minutes**, 226.5 lb mean waking weight, distinct daily HRV 69.6 ms / overnight HRV 68.3 ms and 7h18m mean sleep. Mechanical reserve, delayed lumbar response, wearable sleep-stage accuracy and causal physiology remain bounded.
- W46 opened **Active — November measurement intake / recovery and mechanical continuity**, with **no November testing result or scored 047–050 prediction** in this rollover. Tanita is supplemental, not method-equivalent to Bod Pod or DEXA.
- Synchronized README, LATEST, INDEX, START_HERE, CONCEPTS, OBSERVER_QUICKSTART, NEWCOMER_PATH, DATA_COVERAGE and CHANGELOG. Kept the structured-versus-note discrepancies on November 11, 12, 13 and 15 as annotated rather than changing measurements.
- Governance preserved: Phase 2 — Load Integration / Consolidation / lock-in observation; Phase 2D undeclared; Model Errors 041–046 closed, 047–050 open/forecast-locked/unscored; DQ-011 and historical sleep warnings unresolved; published v1.1.0 tag, protected historical artifacts, DOI lineage, validators and workflow unchanged. **Unreleased** maintenance.
- **Validation:** independent Batch 4 audit, final exact-head CI gate, PR review and post-merge production verification remain separate. This entry does not preclaim approval or release.

### November 9 W44/W45 rollover — Batches 1–3 committed; independent audit and exact-final-head CI/PR pending

- Registered retained private `Daniel_Dataset_v1.38` (371,260 bytes; SHA-256 `4a852beee7ea74895dd4c37a454e14deb32f9cb2667f927abde70d893cdfa85f`) for November 2–8. The original workbook and private operator narrative are not public.
- Appended **7 daily biomarker**, **7 canonical sleep** and **14 reported completed training** rows, with **0 new bounded context events**, preserving earlier exact historical CSV prefixes. Current endpoints are **273 daily**, **273 sleep**, **439 training** through November 8, plus **56 context events** most recently ending November 1; no W45 data are inferred.
- Closed W44 as **consolidated reintegration** while preserving its original prospective opening. Seven paired B1/LI days contributed **385 B1 min / 21.14 recorded mi** and **315 LI min**, or **700 logged minutes across 14 sessions**. Waking weight averaged 226.5 lb, daily HRV 63.4 ms, separate overnight HRV 67.3 ms and sleep 7h21m; no full lumbar clearance, causal recovery mechanism or comprehensively verified expanded-load repeatability is claimed.
- Opened W45 November 9–15 as **Active** under `Pre-snapshot continuity / lumbar-tolerance monitoring` without presuming a training or testing outcome. Existing November 16–17 provider preparation, Tanita comparability, locked forecast registration and Phase 2 governance remain separate.
- Synchronized nine current-facing navigation/coverage/terminology/changelog files to **W45 Active / W44 Closed**, correct live row counts and source identities, preserving original W43/W44 chronology, unresolved DQ-011, Model Errors 047–050 open/locked/unscored, undeclared Phase 2D and frozen published v1.1.0 tag/DOI.
- **Validation:** Batch 1 source/append and Batch 2 report lifecycle checks completed; Batch 3 is a scoped documentation synchronization. **Independent full five-validator testing, integrated audit, final exact-head CI, PR review and production merge/post-merge verification remain pending**, not pre-claimed as passed.

### November 2 W43/W44 rollover — Batches 1–3 committed; integrated audit and CI/PR pending

- Registered exact retained private `Daniel_Dataset_v1.37` (378,166 bytes; SHA-256 `b6a989538909086d267c2dc99fa2488fe6dbf9576066ae5672f7fa9297510620`) covering October 26–November 1. The private workbook and long-form operator narrative remain unpublished.
- Appended **7 daily biomarker**, **7 canonical sleep**, **6 completed training** and **1 bounded mechanical context** record with historical structured prefixes unchanged. Public totals reached **266 daily**, **266 sleep**, **425 training** and **56 context** records through November 1. Omitted training during travel/remediation is not represented by synthetic completed sessions.
- Closed `reports/2026-W43.md` as **conditional restoration**, preserving its original temporal observation boundary: three B1 sessions (165 minutes / 8.89 miles), three LI sessions (140 minutes), **305 logged minutes across six sessions**. The initially restricted loaded hinge, three deliberate no-training days and favorable staged return are reported without claiming full recovery, causal mechanism or repeatable unrestricted loading.
- Documented the operator's Nov 2 clarification: Oct 31 trap bar 3×5 at 45 lb plates per side for **all sets**; Nov 1 3×5 at 45+25 lb plates per side for **all sets**, with the normal heaviest loading level withheld. Trap-bar mass unverified. The private source remains unchanged; an inconsistent VA collection-date reference is unresolved.
- Opened `reports/2026-W44.md` November 2–8 under **Lumbar tolerance consolidation / repeatable normal-execution observation**, with no assigned outcome. Updated nine current-facing surfaces to **W44 Active / W43 Closed**, preserving Phase 2 consolidation, undeclared Phase 2D, prospectively locked open Model Errors 047–050, closed historical outcomes, DQ-011, v1.1.0 release/tag/DOI identity and source boundaries.
- **Validation status:** Batches 1–3 committed; independent five-validator run, integrated audit, exact-head CI, PR review, merge and post-merge checks remain pending and must not be described as passed.

### October 28 W42/W43 rollover — integrated audit recorded; final-head CI/PR review pending

- Appended W42 governed data from exact retained `Daniel_Dataset_v1.36`: **259 daily biomarkers** and **259 canonical sleep** records through **2026-10-25**, **419 completed training** rows through **2026-10-24**, and **55 bounded context-event** rows through **2026-10-25**. Batch 1 appended exactly 7 daily, 7 sleep, 10 genuine completed sessions and 2 materially relevant context events, without deleting or rewriting earlier rows; scheduled resistance rest and travel omissions are not counted as completed sessions.
- Registered the exact v1.36 private-source identity for 2026-10-19 through 2026-10-25 (375,314 bytes; SHA-256 `85d3025957071ae70a5186267b145dec43296f366c8255de793f8828625304e0`). The private workbook and interpretive operator narrative remain unpublished; source references and missing October 25 waking weight retain provenance/missingness boundaries.
- Closed `reports/2026-W42.md` with retrospective descriptor **selective continuity**: 6 B1 / 330 minutes / 18.12 recorded miles and 4 LI / 180 minutes, totaling **510 minutes across 10 completed sessions**. Weekly derived values include 226.3 lb mean waking weight (6 observations), 74.7 ms daily HRV, 44.6 bpm daily resting HR, 58.4 bpm daily average HR, 76.6 ms overnight HRV, 47.7 bpm sleeping HR and 7h58m mean sleep. The long, fragmented final travel night influences the sleep mean; median was 7h30m.
- Distinguished October 19 weighted pull-ups (+10 lb) and feet-elevated pressing, October 22 intended higher-load trap-bar exposure (numeric working mass unverified), standard and reduced-load LI, scheduled rest and the October 24–25 travel interruption. Retrospective training variations are **not** new prospectively registered forecasts or evidence of unrestricted mechanical reserve.
- Opened `reports/2026-W43.md` for October 26–November 1 with **Post-travel return / lumbar movement-tolerance observation**. The already-reported October 26–27 lumbar restriction and difficult hinge execution are explicitly W43 observations, not retroactive W42 pain or preregistered predictions. No W43 data rows have been prematurely appended to the W42 closed source window.
- Synchronized README, LATEST, INDEX, START_HERE, CONCEPTS, observer/newcomer navigation and DATA_COVERAGE to **W43 Active / W42 Closed**, current posture and public row-count endpoints. The canonical broader Phase 2 **Consolidation / lock-in observation** substate, undeclared Phase 2D, open November Model Error 047–050 forecasts/locked scoring, closed 041–046 adjudications, unresolved DQ-011, August source artifacts, and frozen v1.1.0 release/tag/DOI identity are preserved.
- Added the [October 28 post-weekly-rollover integrated integrity audit](docs/audits/2026-10-28-post-weekly-rollover-audit.md) after independent Batch 4 reconciliation: exact v1.36 identity and five unchanged historical CSV prefixes; 27 appended records; 94 source/public value comparisons; seven sleep-stage totals and percentages; W42 metrics and missingness; W43/W42 lifecycle; protected scientific/release governance; bounded privacy disclosure. Pre-audit head `f51b43672bb852110ce1ad9d4a3cc3032b272946` passed **all five original GitHub Actions validators** in [run 40680373055](https://github.com/CDHughett/daniel-longitudinal-public/actions/runs/40680373055), with two retained historical sleep-data warnings and zero errors. **The audit-bearing commit introduces a new exact-head CI gate; PR review, merge and post-merge checks remain pending.** No new release, DOI or Phase 2D declaration is claimed.


### October 19 Model Error 047–050 prospective November registration — audit recorded, final-head CI pending

- Created prospective November 16–17 collection governance in [methodology/2026-11-snapshot-collection-plan.md](methodology/2026-11-snapshot-collection-plan.md), preserving source hierarchy, representative-state preparation, missing/invalid outcomes, assay/protocol comparability and privacy boundaries before the November measurements.
- Atomically appended primary Model Error records **047–050** (registration date 2026-10-19, all **OPEN**, model gpt6-subject-calibrated, calibration_state=pre), increasing the v1 registry from 34 to **38 records** with all 34 historical rows unchanged. Locked forecasts: **047 DunedinPACE 0.76 (point)**; **048 SymphonyAge 40.0–44.0 modeled years (range)**; **049 DEXA fat mass ≤36.0 lb AND lean mass ≥183.0 lb (state)**; **050 formal relative VO₂max ≥52.0 mL/kg/min (state)**.
- The complete prospective evaluation companion [methodology/open_prediction_evaluation_plan_047_050.md](methodology/open_prediction_evaluation_plan_047_050.md) fixes scoring precision, provider/source hierarchy, validation and missingness rules independently for each forecast. Validator protections lock the original narrative, date, domain, model/version, type and predicted value; all outcome/error columns remain blank. The prospective companion is guarded by an exact Git-blob identity check.
- Kept records **041–046 closed and unchanged**; Record 043 remains not supported/overall_improvement_not_met/over. No change to completed-record UDI/concordance results, historical snapshots, Phase 2 — Load Integration or undeclared Phase 2D, W41 Closed/W42 Active, DQ-011 or immutable published v1.1.0/tag/DOI identity.
- Updated current-facing README/LATEST/INDEX, Model Error guidance, methodology navigation, governance and observer/newcomer paths to discover the **four open November predictions** without representing them as observed, scored or merged to main. Added the [October 19 integrated prospective-registration audit](docs/audits/2026-10-19-november-prediction-registration-audit.md), confirming preserved historical rows, exact forecast-to-plan text, scoring boundaries, source caveats, privacy screening and protected governance. **The new audited-head CI, PR review and merge remain separate gates.** No new release is claimed.

### October 19 W41/W42 rollover — live-state synchronization (audit pending)

- Appended W41 governed data from exact retained private `Daniel_Dataset_v1.35`: daily biomarkers and canonical sleep now contain **252 continuous rows each through 2026-10-18**, training **409 completed-session rows through 2026-10-18**, and context index **53 bounded events through 2026-10-14**. Historical CSV content remains an unchanged prefix.
- Registered exact v1.35 private source identity for 2026-10-12 through 2026-10-18 (373,951 bytes; SHA-256 `65dcaa2a2f2e6fb6acfc116dd9290a3d5834de27c26071807e6d05fab6dd61a1`); private workbook and operator narrative were not published.
- Closed `reports/2026-W41.md` as **conditional repeatability**, documenting seven B1 sessions / 385 minutes / 21.14 miles and six LI sessions / 285 minutes, totaling **670 minutes across 13 completed sessions**. Weekly public averages: 226.4 lb waking weight, 70.6 ms daily HRV, 44.6 bpm resting HR, 61.4 bpm daily average HR, 75.7 ms sleep HRV, 51.6 bpm sleeping HR, 7h17m overnight sleep, 1h18m estimated deep sleep and 49m estimated REM.
- Preserved W41's opening question while recording October 14's increase to **5×5 pull-ups** above W40's 5×4 first exposure, and October 17's repeated expanded hinge/grip dose. One bounded context event indexes the later progression without claiming public preregistration or proven cumulative recovery compatibility.
- Opened `reports/2026-W42.md` for October 19–25 with weekly posture `Continued LI progression / recovery-cost and dose-repeatability observation`. No W42 outcome, automatic increase, new Model Error prediction or Phase 2D declaration is asserted.
- Synchronized README, LATEST, INDEX, START_HERE, CONCEPTS, observer/newcomer routes and DATA_COVERAGE to **W42 Active / W41 Closed**, retaining the broader Phase 2 `Consolidation / lock-in observation` substate, protected Model Error outcomes, DQ-011 and frozen v1.1.0 release and DOI identity.
- Added [`docs/audits/2026-10-19-post-weekly-rollover-audit.md`](docs/audits/2026-10-19-post-weekly-rollover-audit.md) to document source identity, independent arithmetic, exact append-only preservation, progression and recovery inference limits, privacy and governance boundaries, and the pre-audit five-validator PASS. The audited final-head five-validator CI run remains a separate mandatory gate before PR review or merge; no publication to `main` is claimed.

### October 12 W40/W41 rollover — data, reports and live-state synchronization (audit pending)

- Appended W40 public structured data from exact retained `Daniel_Dataset_v1.34`: daily biomarkers and canonical sleep now contain 245 continuous rows through 2026-10-11, completed training contains 396 session rows through 2026-10-11, and the bounded context index contains 52 events with latest end date 2026-10-10.
- Registered v1.34 private-source identity for 2026-10-05 through 2026-10-11 (369,524 bytes; SHA-256 `dc2171850bade2a929108dc39bdadaac0672209b784c6341664004b46ab54ff7`); private workbook bytes are not published, and historical curated CSV prefixes were preserved.
- Closed `reports/2026-W40.md` with retrospective descriptor **controlled expansion**: 7 B1 sessions / 385 minutes / 21.14 miles, 6 Load Integration sessions / 275 minutes, and 660 formal training minutes across 13 completed sessions. Reproduced weekly averages from public structured data: 227.0 lb waking bodyweight, 72.4 ms daily HRV, 43.9 bpm resting HR, 59.9 bpm daily average HR, 82.6 ms sleep HRV, 45.6 bpm sleeping HR, 7h11m overnight sleep, 1h36m estimated deep sleep and 59m estimated REM.
- Recorded October 7 pull/press and October 10 hinge/grip changes as **completed first exposures**, while preserving the difference between the original W40 unchanged-baseline opening plan and the actual within-week schedule. Added `protocols/load-integration-progression-exposures-2026-W40.md` as retrospective exposure documentation, **not** a backdated prospective registration or new phase declaration.
- Opened `reports/2026-W41.md` for 2026-10-12 through 2026-10-18 with posture `Structured LI progression / repeatability observation`; repeated-dose recovery, mechanical control, normal-life compatibility and nutritional adequacy remain questions rather than predetermined results.
- Synchronized README, LATEST, INDEX, START_HERE, CONCEPTS, observer/newcomer guidance and DATA_COVERAGE to W41 active / W40 closed, including current data counts and endpoints. Preserved the broader Phase 2 `Consolidation / lock-in observation` substate, protected Model Error decisions, unresolved DQ-011 and fixed v1.1.0 release/DOI identity.
- Added [`docs/audits/2026-10-12-post-weekly-rollover-audit.md`](docs/audits/2026-10-12-post-weekly-rollover-audit.md), documenting exact source identity, append-only integrity, W40 arithmetic, lifecycle/phase/release boundaries, and a first-run executive-dashboard coherence failure corrected without changing validators or scientific data.
- Extended the existing validation workflow's push trigger to include `w*-rollover` branches, permitting all five original validators to run before a pull request. The corrected pre-audit branch-head run passed all five validators; an additional run must pass against this audit/changelog final head before PR/merge review. Published release/DOI state remains unchanged.

### October 5 W39/W40 rollover and integrated coherence audit

- Extended the governed public machine-readable layer through closed W39: 238 daily-biomarker rows and 238 canonical sleep rows through 2026-10-04, 383 completed training sessions through 2026-10-04, and 51 bounded context events through 2026-09-29.
- Registered exact private-source provenance for `Daniel_Dataset_v1.33` covering 2026-09-28 through 2026-10-04 (366,510 bytes; SHA-256 `c49f1806b140d49cfb956b8bd2f083c9e18c20455f1126ce6b5f39e28c76444c`).
- Closed `reports/2026-W39.md` as a short-interruption retention observation and opened `reports/2026-W40.md` with weekly posture `Consolidation / full-home baseline observation`; no progression, Phase 2D declaration, new Model Error record, or recovery intervention was introduced.
- W39 public metrics reproduce from committed structured data as 228.7 lb morning bodyweight, 65.6 ms daily HRV, 45.0 bpm resting HR, 60.7 bpm daily average HR, 71.3 ms sleep HRV, 50.7 bpm sleep HR, 7h20m total sleep, 1h20m deep sleep, 58m REM, 5 B1 sessions / 275 minutes / 15.10 miles, 5 Load Integration sessions / 225 minutes, and 500 formal training minutes across 10 sessions.
- Advanced README, LATEST, INDEX, observer/newcomer guidance, START_HERE, and CONCEPTS to W40 active / W39 closed while preserving the broader Phase 2 `Consolidation / lock-in observation` substate.
- The integrated coherence/drift pass found stale current-posture state in START_HERE and CONCEPTS that the previous validator did not protect; both live surfaces were corrected without rewriting historical documents or conceptual examples.
- Hardened `tools/validate_coherence.py` so active week, most-recent-closed week, and current weekly posture are derived dynamically from the live weekly-report lifecycle rather than weekly hard-coded constants.
- Added direct coherence protection for current weekly posture across README/LATEST/INDEX/START_HERE/CONCEPTS and for README/LATEST structured-data row-count/endpoints derived from the committed CSVs.
- Added `docs/audits/2026-10-05-post-weekly-rollover-audit.md` covering source identity, append-only preservation, W39 arithmetic, sleep/training/context semantics, lifecycle, current-state synchronization, drift findings, privacy, scientific/release invariants, and the final CI gate.
- Model Error records 041–046 remain closed, Record 043 remains not supported / `overall_improvement_not_met` / over, DQ-011 remains unresolved, Phase 2D remains undeclared, and published v1.1.0/tag/DOI identity remains unchanged.
- Final merge readiness requires a green five-validator pull-request run on the audited branch head; any later content mutation reopens that gate.


### September 29 validation-hardening audit

- Added `docs/audits/2026-09-29-validation-hardening-audit.md` covering the legacy temperature-field semantic boundary, the new latest-weekly-rollover validator, validator-inventory anti-drift, release-candidate package coverage, change boundaries, and preserved scientific/release invariants.
- Confirmed the new weekly-rollover validator independently reproduces W38 from committed public data as 230.2 lb morning bodyweight, 67.1 ms daily HRV, 44.9 bpm resting HR, 60.4 bpm daily average HR, 73.7 ms sleep HRV, 50.7 bpm sleep HR, 7h29m total sleep, 1h16m deep sleep, 58m REM, 6 B1 sessions, 5 Load Integration sessions, and 556 formal training minutes.
- Confirmed PR validation passes all five current Python validators on the hardening branch.
- Final merge readiness remains contingent on a green validation run including this audit artifact/changelog entry and, after merge, a successful main-branch release-candidate package verification because that workflow is part of the hardening scope.


### September 29 weekly-rollover and temperature-semantics hardening

- Clarified the legacy v1 `body_temp_f` field across `DATA_DICTIONARY.md`, `schemas/machine-readable-layer-v1.md`, and `MEASUREMENT_SOURCES.md`: RingConn-derived Daily Biomarkers values represent wearable skin temperature, not clinical/core body temperature.
- Preserved the existing `body_temp_f` column and all historical values for v1 backward compatibility; no data rewrite or inferred temperature correction was introduced.
- Added `tools/validate_weekly_rollover.py`, a read-only validator that dynamically identifies the newest active and immediately preceding closed weekly reports, verifies contiguous seven-day windows, recomputes the latest closed report's structured weekly metrics from committed daily/sleep/training data, checks B1/Load Integration exposure notes, and requires an exact registered private-source manifest entry for the closed observation window.
- Added the latest weekly rollover validator to the normal pull-request/push validation workflow and to current observer/verification documentation.
- Hardened `tools/validate_coherence.py` so the weekly-rollover validator cannot silently disappear from current validation documentation or observer navigation.
- Expanded release-candidate package verification to run the complete current validator suite both before packaging and again from the extracted immutable archive, including the previously omitted post-release coherence validator.
- No scientific data row, weekly report result, phase declaration, training prescription, Model Error outcome, DQ status, August snapshot interpretation, published release identity, Git tag, or DOI lineage is changed by this hardening batch.


### September 29 W38/W39 post-rollover audit

- Added `docs/audits/2026-09-29-post-weekly-rollover-audit.md` covering source identity, exact historical-prefix preservation, W38 arithmetic reproduction, canonical sleep semantics, training/context representation, weekly lifecycle, current-state synchronization, privacy, release/phase/model-error invariants, and CI.
- The audit reproduced W38 from the public structured layer: 230.2 lb morning bodyweight, 67.1 ms daily HRV, 44.9 bpm resting HR, 60.4 bpm daily average HR, 73.7 ms sleep HRV, 50.7 bpm sleep HR, 7h29m total sleep, 1h16m deep sleep, 58m REM, and 556 formal training minutes.
- Corrected one narrow derived W38 bodyweight-comparison sentence: the difference between the unrounded W37 and W38 six-measurement means is approximately 2.3 lb. The prior 2.4-lb wording resulted from subtracting separately rounded display means; no underlying daily weight or reported weekly mean changed.
- Confirmed exact append-only preservation of the five governed public/provenance files and retained the 2026-09-27 zero-session day without a synthetic training row.
- Confirmed W39 active / W38 closed lifecycle, `Consolidation / post-travel return observation` weekly posture, unresolved reserve replication, undeclared Phase 2D status, closed Model Error 041–046 state, unresolved DQ-011, and fixed v1.1.0 release/DOI identity.
- Privacy review found no newly introduced direct contact/location identifiers, private names screened during source lock, private binary artifact, or unnecessary travel/family detail.
- The corrected pre-audit content head passed all four repository validation layers. Final merge readiness remains contingent on a green validation run including this audit artifact and changelog entry.


### September 29 W39 current-state synchronization

- Advanced `LATEST.md`, `README.md`, and `INDEX.md` to W39 active / W38 closed while preserving the broader Phase 2 `Consolidation / lock-in observation` substate.
- Reframed the immediate weekly posture as `Consolidation / post-travel return observation`: travel-directed omissions are not training debt, ordinary return is observed before progression, and the unresolved reserve question remains secondary until normal conditions are restored.
- Updated README and LATEST machine-readable summaries to the governed W38 extension: 231 daily rows through 2026-09-27, 231 canonical sleep rows through 2026-09-27, 373 completed training sessions through 2026-09-26, and 50 bounded context events through 2026-09-27.
- Advanced `docs/OBSERVER_QUICKSTART.md` and `docs/NEWCOMER_PATH.md` so the most recent closed report is W38 and the weekly-versus-broader state distinction reflects the W39 posture.
- Advanced `tools/validate_coherence.py` to protect W39 active / W38 closed pointers and the post-travel return posture while retaining the published v1.1.0 release identity and canonical broader substate.
- No scientific data, phase declaration, training prescription, Model Error outcome, DQ status, August snapshot interpretation, published release identity, Git tag, or DOI lineage is changed by this synchronization batch.


### September 29 W38 closeout and W39 initialization

- Closed `reports/2026-W38.md` as the retrospective record for 2026-09-21 through 2026-09-27.
- Preserved the Week 38 reserve-replication question as unresolved because no second interpretable capacity probe occurred; repeated subjective ease was not converted into a progression claim.
- Recorded Week 38's primary retrospective finding as governed consolidation: repeated ease did not trigger escalation, and travel-directed omissions did not trigger compensatory workload or training debt.
- Opened `reports/2026-W39.md` for 2026-09-28 through 2026-10-04 with weekly operating posture `Consolidation / post-travel return observation`.
- Carried forward the lower observed bodyweight state, the unresolved reserve/progression question, the 2026-09-18 supplementation-context boundary, DQ-011, and undeclared Phase 2D status without strengthening any of them beyond the source evidence.
- Preserved Model Error records 041–046 as closed and introduced no new formal prediction, protocol expansion, recovery intervention, release identity, Git tag, or DOI change.
- Current-facing pointer synchronization is handled in the companion rollover batch before this draft PR becomes merge-ready.


### September 29 W38 machine-readable extension and provenance registration

- Extended governed public daily-biomarker and canonical sleep coverage through `2026-09-27`, producing 231 continuous daily rows in each dataset.
- Added 11 completed W38 training-session rows through `2026-09-26`, advancing the training dataset to 373 sessions; 2026-09-27 remains represented as a zero-session day without a synthetic training row.
- Added one bounded W38 travel/context event covering the 2026-09-26 through 2026-09-27 portion of an out-of-town travel period, advancing the context index to 50 events while preserving that the travel interval continued beyond the W38 report window.
- Registered exact source provenance for `Daniel_Dataset_v1.32` (368,070 bytes; SHA-256 `a9f03dde03a8b71846ede5fdec3214fe9009b93fca27c54f4bf587107a38a870`) covering 2026-09-21 through 2026-09-27.
- Preserved mixed source-date encoding through controlled ISO date-index normalization without changing associated biological, sleep, or training values.
- Preserved explicit Sleep Log awake totals rather than deriving `awake_min` from time-in-bed minus total sleep.
- Kept the W38 travel representation privacy-minimized and limited to analytically relevant context.
- Updated `data/DATA_COVERAGE.md` to the new live structured counts and endpoints.
- No W38 report lifecycle, phase, protocol, Model Error, DQ, August snapshot, published release, Git tag, or DOI state is changed by this batch.


### September 22 supplementation-architecture disclosure

- Added `protocols/supplementation-architecture-2026-09-18.md` to preserve a material supplementation transition effective 2026-09-18 and first disclosed to the public archive on 2026-09-22.
- Preserved the distinction between effective exposure date and documentation date; the change was not represented as contemporaneous evidence in the completed `Daniel_Dataset_v1.31` source.
- Added an explicitly labeled post-closeout disclosure to `reports/2026-W37.md` without changing its quantitative values, closeout decision, reserve interpretation, Model Error state, phase state, or DQ-011.
- Added the supplementation transition as active protocol context in `reports/2026-W38.md` and `LATEST.md`, with possible sleep/resting-HR observations retained as hypothesis-generating rather than causal.
- Added direct protocol discoverability in `INDEX.md`.
- Did **not** create a new `data/context_events_v1.csv` row because the current v1 schema requires canonical private-source provenance and the transition was not preserved in v1.31; no source locator was fabricated to manufacture structured completeness.
- No B1 or Load Integration prescription, phase declaration, Model Error outcome, DQ status, August snapshot interpretation, published release identity, Git tag, or DOI lineage is changed by this batch.

### September 21 observer-legibility hardening and simulation audit

- Expanded `tools/validate_coherence.py` rather than creating a fifth validator, adding anti-drift checks for current-facing validation-documentation roles, task-based first-contact navigation, plain-language current-state bridges, and preservation of the deeper terminology layer.
- Protected the distinct roles of README, START_HERE, OBSERVER_QUICKSTART, NEWCOMER_PATH, FOR_OBSERVERS, and INDEX so future edits do not silently recreate competing mandatory reading paths.
- Added checks preventing stale two-validator wording from returning to the current-facing validation documents cleaned in Batch 1.
- Added checks preventing stacked `low-salience`, `trait-like`, and `trait-level` session jargon from returning to README/LATEST while requiring the precise glossary definitions to remain available in `docs/CONCEPTS.md`.
- Updated `tools/README.md` and `VERIFICATION.md` to document the expanded coherence boundary.
- Added `docs/audits/2026-09-21-post-audit-legibility-observer-simulation.md` with casual-reader, skeptical-reviewer, and data-analyst simulations of the completed cleanup stack.
- No scientific data, weekly report evidence, protocol, phase declaration, Model Error outcome, DQ status, release identity, Git tag, or DOI lineage is changed by this batch.


### September 21 live-facing language simplification

- Added a plain-language current-state summary to `README.md` and `LATEST.md` before the formal phase/substate/posture labels.
- Replaced stacked front-surface execution descriptors such as `low-salience / ambient / trait-like / trait-level` with the parent phrase `low-overhead` where a first-contact reader does not need session-level classification detail.
- Preserved the precise execution vocabulary in `docs/CONCEPTS.md`, closed/active weekly reports, and the structured training layer rather than flattening the underlying research record.
- Added direct glossary routing from the live state surfaces for reserve, capacity versus exposure, weekly operating posture, B1, and Load Integration.
- Kept the current W38 reserve-replication question, broader consolidation/lock-in substate, Phase 2 declaration, DQ-011 status, Model Error outcomes, release identity, tag, and DOI lineage unchanged.


### September 21 first-contact navigation compression

- Reduced the README first-contact table to five task-based entry points: understand the project, see current state, inspect structured evidence, audit claims, or browse the full index.
- Removed circular orientation instructions that required readers arriving from README/START_HERE to reread the same front-door documents.
- Established `docs/OBSERVER_QUICKSTART.md` as the single short ordered audit route.
- Reframed `docs/NEWCOMER_PATH.md` as an optional extended learning curriculum rather than a prerequisite.
- Reframed `docs/FOR_OBSERVERS.md` as a skeptical-review reference/checklist rather than a competing linear route.
- Updated `INDEX.md` so first-contact navigation is task-based and the live validator inventory remains centralized in `tools/README.md`.
- No scientific data, weekly report, current system state, protocol, phase declaration, Model Error outcome, DQ status, release identity, tag, or DOI lineage is changed by this batch.


### September 21 terminology bridge and state-label compression

- Expanded `docs/CONCEPTS.md` with plain-language definitions for weekly operating posture, Data-Quality (DQ) records, capacity versus exposure, and reserve as a capacity concept.
- Expanded the B1 and Load Integration glossary entries with concrete current-implementation descriptions while keeping exact prescription details governed by the training record.
- Added a compact state-label hierarchy to `docs/START_HERE.md` showing the relationship among declared phase, broader operating substate, weekly operating posture, and session-level observations.
- Explicitly documented that lower-level evidence such as one reserve observation does not automatically change prescription, substate, or phase.
- No dataset value, weekly report, protocol, phase declaration, Model Error outcome, DQ status, release identity, tag, or DOI lineage is changed by this batch.


### September 21 post-weekly-update validation-documentation drift cleanup

- Reconciled current-facing validation descriptions in `docs/START_HERE.md`, `DATASET_OVERVIEW.md`, `docs/FOR_OBSERVERS.md`, `data/DATA_COVERAGE.md`, and `methodology/README.md` with the live four-validator repository architecture.
- Centralized the evolving full validator inventory in `tools/README.md` and `VERIFICATION.md` where duplication was not necessary.
- Preserved more specific validator descriptions where they directly improve observer or dataset interpretation.
- Historical audits, archived documents, release notes, scientific data, weekly reports, phase state, protocol state, Model Error outcomes, DOI/release identity, and DQ-011 are unchanged.


### September 21 W37 closeout and W38 rollover

- Closed `reports/2026-W37.md` as the retrospective record for 2026-09-14 through 2026-09-20, preserving successful post-travel re-entry and the 2026-09-20 unofficial capacity probe as preliminary reserve evidence rather than an automatic progression trigger.
- Opened `reports/2026-W38.md` for 2026-09-21 through 2026-09-27 with weekly operating posture `Consolidation / reserve-replication observation`.
- Preserved the broader Phase 2 substate as `Consolidation / lock-in observation`; no Phase 2D declaration or protocol expansion was introduced.
- Advanced current-state pointers in `LATEST.md`, `README.md`, `INDEX.md`, `docs/OBSERVER_QUICKSTART.md`, and `docs/NEWCOMER_PATH.md` to W38 active / W37 closed.
- Synchronized README structured-coverage summaries with the governed W37 extension through 2026-09-20.
- Advanced `tools/validate_coherence.py` to protect W38/W37 current-state pointers and the new weekly posture while retaining the published v1.1.0 release identity and broader canonical substate.
- Corrected the live INDEX release orientation from the stale v1.0.0 label to the published v1.1.0 release without altering frozen release identity, tag, or DOI lineage.
- Model Error records 041–046, DQ-011, August snapshot state, release version, Git tag, and DOI state remain unchanged.
- Added `docs/audits/2026-09-21-post-weekly-rollover-audit.md` documenting append-only preservation, W37 arithmetic reproduction, lifecycle synchronization, privacy review, invariant checks, and the final CI gate.


### September 21 W37 machine-readable extension and provenance registration

- Extended governed public daily-biomarker and canonical sleep coverage through `2026-09-20`, producing 224 continuous daily rows in each dataset.
- Added 12 completed W37 training-session rows for 2026-09-15 through 2026-09-20, advancing the training dataset to 362 sessions through `2026-09-20`; 2026-09-14 remains represented as a zero-session day without a synthetic training row.
- Added four bounded W37 context events for the travel/rest continuation, yard-work workload, acute pre-sleep stress exposure, and unofficial end-of-week capacity probe, advancing the context index to 49 events.
- Preserved the corrected `2026-09-18 body_temp_f=96.31` value from the closed v1.31 source.
- Registered exact private-source provenance for `Daniel_Dataset_v1.31` (370,947 bytes; SHA-256 `58828f4a84900fa2cb0b6002539b8f5ae125b237c8c8f1e202427bc28142459a`) covering 2026-09-14 through 2026-09-20.
- Updated `data/DATA_COVERAGE.md` to the new live structured counts and endpoints.
- Reviewed two v1.31 free-text B1 HRV references that differ from the dedicated Daily Biomarkers HRV cells. The canonical public `daily_hrv_ms` extraction remains tied to the dedicated structured cells; private free-text notes remain unchanged and no inferred replacement was introduced.
- Preserved DQ-011 as open for the recorded 2026-09-08 daily resting-heart-rate value; no W37 source evidence resolves that earlier question.
- No weekly-report lifecycle, phase, protocol, model-error, August snapshot, published release, tag, or DOI state is changed by this batch.


### September 14 post-release coherence drift cleanup

- Reconciled `LATEST.md` to the published v1.1.0 version DOI `10.5281/zenodo.22759132` and all-versions DOI `10.5281/zenodo.20815611` rather than the prior v1.0.0 DOI.
- Reconciled `VERSIONING.md` to the published v1.1.0 state, including the finalized version DOI, all-versions DOI, and frozen release commit, while retaining the prior v1.0.0 DOI as historical release identity.
- Reconciled the current release-metadata and CI sections of `VERIFICATION.md` and documented the new fourth read-only coherence-validation layer without rewriting its dated historical version notes.
- Separated the immediate **weekly operating posture** (`Consolidation / re-entry observation`) from the broader Phase 2 **consolidation / lock-in observation** substate so short-term travel re-entry language does not appear to conflict with the canonical phase map.
- Updated observer and newcomer paths to use W36 as the most recent closed week and to describe the August TruDiagnostic / Record 043 state as complete rather than pending.
- Preserved historically correct pending/open language in dated contemporaneous documents rather than rewriting history.
- Added `tools/validate_coherence.py` to protect live release identity, DOI roles, weekly pointers, completed August orientation language, current versioning/verification surfaces, and weekly-versus-broader substate wording.
- Added the coherence validator to GitHub Actions and documented it in `tools/README.md`.
- Added `docs/audits/2026-09-14-post-release-coherence-drift-cleanup.md` documenting the repair scope and preservation boundary.

### September 14 post-publication reconciliation

- Reconciled `CITATION.cff` to the authoritative finalized v1.1.0 Zenodo version DOI `10.5281/zenodo.22759132` after external publication.
- Recorded the Zenodo all-versions DOI `10.5281/zenodo.20815611` in release-facing metadata and documentation.
- Recorded the published GitHub `v1.1.0` tag boundary at frozen commit `92126e1cc882c3822d9e03b30b11cfc1d30b4fbb` and release-package SHA-256 `f7bad6d466c28d85fc263128083fe37d9039cb116cff67fb1c8a35482d5ce0a9`.
- Added the Batch 5B publication-reconciliation audit and updated the v1.1.0 release notes from candidate state to published state.
- Disclosed the immutable intermediate Zenodo record labeled `v1.1.0` (`10.5281/zenodo.22759127`) while designating `10.5281/zenodo.22759132` as the finalized version-specific DOI for the frozen Batch 5A package.
- Updated release-metadata validation semantics to accept the authoritative post-publication v1.1.0 DOI without changing canonical data, scientific interpretation, phase state, protocol state, or the frozen release tag.

---

## [1.1.0] - 2026-09-14

### Added

- Completed and integrated the August 2026 coordinated biological/performance snapshot across DEXA, VO₂, Bod Pod/COSMED, TruAge, Advanced TruAge, and TruHealth source artifacts.
- Added snapshot-specific cross-layer validation protecting the August structured row, epigenetic layer, source-role reconciliation, Model Error 043 closure, checksum manifest, and seven protected August source artifacts.
- Added a governed machine-readable public layer for daily biomarkers, training exposure, and contextual events, while retaining canonical sleep as a separately governed daily dataset.
- Added explicit private-source provenance registration for retained `Daniel_Dataset` source states when immutable files were available for hashing.
- Added and maintained bounded data-quality records, including DQ-011 for the recorded 2026-09-08 resting-heart-rate value pending source verification.
- Added post-snapshot, weekly-rollover, and v1.1.0 release-readiness audits.
- Added a read-only release-candidate packaging workflow that creates an exact-commit ZIP, reruns all validators from the extracted package, reparses structured CSVs, screens for private spreadsheet/workbook filenames, inventories packaged files, computes SHA-256, and uploads the verified package as a temporary Actions artifact.

### Changed

- Closed the recent protected Model Error block 041–046, including Record 043 as `overall_improvement_not_met` / not supported / `over`, without rewriting the original prediction or scoring window.
- Expanded public structured coverage through 2026-09-13 to 217 daily-biomarker rows, 217 canonical sleep rows, 350 completed training-session rows through 2026-09-12, and 45 bounded context events.
- Corrected training-endpoint validation semantics so a represented day with zero completed training sessions does not require a synthetic training row.
- Hardened repository validation around weekly lifecycle continuity, current-state synchronization, machine-readable schema/provenance rules, protected historical training rows, source-artifact checksums, and August snapshot consistency.
- Completed source-backed August Bod Pod structured fields after Record 043 adjudication; this supplemental completion does not rescore Record 043.
- Aligned release-facing metadata to candidate version `1.1.0` dated 2026-09-14 while retaining the existing Zenodo DOI identifier pending authoritative external version-DOI verification during publication.
- Preserved W37 as the active weekly observation window and W36 as the most recent closed window; no release-driven phase or protocol transition was introduced.

### Release boundaries and limitations

- The archive remains a single-subject longitudinal observational record, not a clinical trial or population-level efficacy claim.
- Open or restricted data-quality items remain disclosed, including historical sleep reconciliation notes and DQ-011; no unsupported replacement values were introduced to make the release cleaner.
- Exact private-source hashes remain unavailable for some historical workbook versions and are explicitly left missing rather than reconstructed.
- The current training architecture remains B1 + Load Integration under Phase 2; Phase 2D remains undeclared.
- The v1.1.0 candidate does not itself create a final Git tag, GitHub release, Zenodo version, or authoritative new version DOI.

Release notes: [`docs/releases/v1.1.0.md`](docs/releases/v1.1.0.md)

---

## Historical detail

The full pre-v1.1.0 live changelog, including detailed commit-level and audit-level entries accumulated under `[Unreleased]`, is preserved byte-for-byte at [`docs/archive/CHANGELOG_PRE_V1.1.0.txt`](docs/archive/CHANGELOG_PRE_V1.1.0.txt).

Earlier archived changelog history remains at [`docs/archive/CHANGELOG_ARCHIVE.md`](docs/archive/CHANGELOG_ARCHIVE.md).
