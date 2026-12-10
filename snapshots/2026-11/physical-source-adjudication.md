# November 2026 physical-source adjudication

**Review date:** 2026-12-10  
**Observation date:** 2026-11-16  
**Disposition:** 049 closed / supported; 050 open / evidence incomplete. Molecular records 047–048 remain open.

This is a dated, limited transcription and adjudication, separate from the [November 23 artifact intake](2026-11%20Epoch.md), the [November collection plan](../../methodology/2026-11-snapshot-collection-plan.md), and the [October 19 locked scoring plan](../../methodology/open_prediction_evaluation_plan_047_050.md). The [atomic registration](https://github.com/CDHughett/daniel-longitudinal-public/commit/36936f042e2a37a011efe18e7ffda7fc2ee3c22a) remains unchanged. The source PDFs, appointment records, and operator notes are not republished here. This extract omits direct identifiers and private access links; it is not a certification that preexisting archive binaries are sanitized.

## 049 | DEXA: closed / supported

The full November 16 DexaFit DEXA report and its page 7 scan history were checked against the already archived summary and body-composition images. The dated scan-history row identifies both required total compartments directly. The August and November original reports are from the same provider and facility, with the same labeled whole-body fat and lean fields; the November scan history itself compares the two as successive scans. No material incompatibility or provider invalidation was identified. The exact scanner serial number, software revision, independent hydration and procedure start time were not verified and are not inferred.

| Registered condition | November provider value | Comparison |
|---|---:|---|
| Total fat mass ≤36.0 lb | 33.5 lb | Met |
| Provider-defined total lean mass ≥183.0 lb | 184 lb | Met |

Both clauses held. `actual_value=1`, `error_absolute=0`, `error_direction=none`, `error_pct=0%`. At provider-displayed precision, the August scan-history row shows 39.9 lb fat and 185.3 lb lean. The fixed registration used 40.0 lb fat; both source representations are retained, with no post-outcome change to the locked comparator or thresholds. On the report-to-report comparison, fat mass is 6.4 lb lower and lean mass is 1.3 lb lower; meeting the lean floor is not unchanged lean mass or independent proof of muscle retention.

The [structured snapshot](../../data/biomarker_snapshot.csv) receives a `partial_dexa` row with the reported November DEXA fields. The corresponding molecular and Bod Pod fields are empty. Tanita, bodyweight logs and derived estimates are excluded. The private original November DEXA PDF was retained and reviewed (SHA-256 `b80bd71cc4989af9ef9e75f20ae6a3cb8ab072b726d6d73555ce995f44620644`); it was not added to Git. The two already-archived source image identities are preserved in the [November checksum manifest](checksums.txt).

## 050 | VO₂max: open / not adjudicated

The complete five-page DexaFit November provider summary reports relative VO₂max of **49 mL/kg/min** (page 1, repeated in the report). Its bytes match the already archived formal summary. The August archived five-page provider summary reports **50 mL/kg/min** (page 1); this independently confirms the August displayed comparator from the same reporting series. These are provider-displayed integers, not invented underlying decimals. The November report's separately displayed change indicator is not used to derive a more precise endpoint. The November tested number is below the locked **52.0 mL/kg/min** threshold, but that is an observation, not yet a scored miss.

The two appointments were booked with the same provider, facility and VO₂ test service; the [W46 collection account](../../reports/2026-W46.md) identifies November treadmill testing. The participant described reaching the end of the November walking stages rather than an independently verified maximal endpoint. The summary does not establish the actual stage protocol and termination/validity determination, or the bodyweight used for normalization. A DEXA total mass is not a substitute for that weight; same-site appointment labels and a generic reference table are not proof of a matched protocol. No test invalidity is inferred, and no score is assigned in either direction until the required source facts are verified. A provider test worksheet, metabolic-cart session export, or written provider confirmation for the original tests could resolve the gap. A later running test cannot substitute for the original November test.

The corresponding August and November PDF identities match their existing manifests. No changes were made to binary bytes or checksum declarations. No wearable estimate, lean-mass-relative metric or absolute VO₂ substitutes for the registered measure.

## Registry and scope

The original 049 prediction text and registration fields remain unchanged; the closure is appended in the [registry](../../data/model_error/model_error_gap_v1.csv). The outcome and error fields of 047, 048 and 050 remain blank. The validator protects the 049 closure fields and continues to protect unchanged registrations and open rows. The [state concordance tracker](../../data/model_error/udi_by_type_tracker.csv) appends 12/15 = 0.80; 050 is not counted and magnitude UDI is unchanged. These source and prediction dispositions do not declare a phase, prescribe training, assess clinical change or complete the molecular snapshot.
