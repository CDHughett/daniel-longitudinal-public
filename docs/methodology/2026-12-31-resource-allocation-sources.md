# December 31, 2026 · Batch 6 sources and calculations

The [retrospective report](../../reports/2026-12-31-resource-allocation-pivot.md) follows the [December 3 plan](../../reports/2026-W48.md#dated-contextual-amendment-2026-12-03-resource-allocation-pivot). Calendar dates below refer to 2026 unless otherwise stated. The device week starts Sunday. The [study week](../WEEK_INDEXING.md) starts Monday.

## Digital Wellbeing

The November figures come from the [archived baseline](2026-12-03-digital-exposure-transition.md). The [completed mixed week](2026-12-07-resource-allocation-pivot-initial-followup.md) stays separate. The new December 6–12 views confirm the [earlier intake](2026-12-14-first-full-post-transition-device-week.md) and count once. The last two full weeks use the December 31 captures.

| Sunday–Saturday | Phone headline per day | X time | ChatGPT time | X notifications | X opens |
|---|---:|---:|---:|---:|---:|
| Nov 8–14 | 8h 54m | 30h 54m | 16h 13m | 7,896 | 4,289 |
| Nov 15–21 | 9h 44m | 33h 15m | 21h 09m | 9,122 | 4,937 |
| Nov 22–28 | Unavailable | 20h 47m | 14h 14m | 6,561 | 3,478 |
| Nov 29–Dec 5 · mixed | 7h 54m | 17h 43m | 11h 56m | 4,944 | 2,863 |
| Dec 6–12 | 6h 03m | 43m | 7h 53m | 0 | 39 |
| Dec 13–19 | 6h 21m | 17m | 4h 18m | 0 | 7 |
| Dec 20–26 | 6h 29m | 4m | 5h 00m | 0 | 2 |

App values are displayed weekly totals. The last week illustrates why these take precedence over rounded daily counters. X displays zero minutes and zero opens per day alongside 4 minutes and 2 opens for the week. ChatGPT displays 42 minutes per day alongside 5 hours, 95 notifications and 214 opens for the week. The December 13–19 ChatGPT duration comes from the most-used panel. Its notification and open counts remain unavailable.

Across the first and last three rows respectively, X totals 5,096 and 64 minutes. ChatGPT totals 3,096 and 1,031 minutes. Adding the two durations gives 8,192 and 1,095 minutes. Percentage change uses the baseline as denominator. No exact daily export supports the alternative December 3–23 or 4–24 windows. No graph bars were converted to daily values.

### Whole-phone comparison

Only the first two weeks of each three-week period have matching headline coverage. The separate screen-on balance uses a different measure. Estimated totals multiply the two displayed daily means by seven days each. All entries below are minutes.

| Quantity | Nov 8–21 | Dec 6–19 | Change |
|---|---:|---:|---:|
| Estimated phone total | (534 + 584) × 7 = 7,826 | (363 + 381) × 7 = 5,208 | −2,618 |
| X plus ChatGPT | 3,849 + 2,242 = 6,091 | 60 + 731 = 791 | −5,300 |
| Estimated total less both apps | 1,735 | 4,417 | +2,682 |

Subtracting the two app sums estimates a remainder. Rounding, possible overlapping use and the lack of other-device records limit interpretation. A precise transfer of hours between activities cannot be measured here.

The mixed-week display shows 14h 15m of YouTube against its then-displayed prior three-week mean of 6h 52m. December 6–12 and 13–19 show 20h 26m and 22h 46m, about 49.8% of the estimated whole-phone total for those two weeks combined. On December 20–26 Chrome accounts for 8h 03m of the 12h 32m labeled Social. The category alone cannot establish purpose or X use in a browser.

### Partial and repeated views

- The new W49 panels for November 29–December 5 show activity only on Friday and Saturday, a 6h 22m headline and 7 minutes on X with 11 opens and zero notifications. They conflict with the earlier complete display. These views are retained separately and contribute to neither comparison.
- W53 spans December 27, 2026 through January 2, 2027. The in-progress view shows one minute, one open and zero X notifications. It is outside the comparison.
- Titled app views establish the date and duration. Adjacent cropped open counts are paired by selected week, capture sequence and repeated notification totals. The repeated zeros alone cannot identify an app. Repeated views never add to the counts.

## Workbook evidence

At the reviewed commit `d354ca6ad5f4c8b1ff5bfea1676feab685b7679d`, the public [daily](../../data/daily_biomarkers_v1.csv), [overnight](../../data/sleep_longitudinal_v1.csv), [training](../../data/training_blocks_v1.csv) and [context](../../data/context_events_v1.csv) records ended December 27. The review used v1.38–v1.46. Source dates use the ordered workbook week to resolve day-only cells. Dedicated Daily Biomarkers fields govern when free text differs. The Sleep Log supplies overnight values by wake date.

**Cross-check through December 27.** The 53 dates from November 5 matched on all four daily fields (waking weight, daily HRV, resting and average heart rate) and all three overnight fields (sleep minutes, overnight HRV and sleeping heart rate). All 95 completed sessions matched by date and block on duration and perceived exertion. That gives 53 × 7 + 95 × 2 = 561 matched numeric fields. This check covers those fields only.

The v1.38–v1.42 and v1.44 copies matched the [registered file identities](../../data/source_provenance/daniel_dataset_private_manifest.csv). The v1.43 and v1.45 copies available for this review differed in byte size and digest from the registered files. The reason is unknown. The existing registrations and public rows remain authoritative. The table identifies the two comparison copies and the interim v1.46 copy used here. None supersedes a registration or establishes the identity of a future closed workbook.

| Review copy | Bytes | SHA-256 of available copy |
|---|---:|---|
| v1.43 | 379,567 | `8b03fab34346e60810b64da719d430041bdea6289d2b1b06b1709dc948735338` |
| v1.45 | 391,946 | `8d549fe52efff309b2012e9732f5d1f39746ee7b9addac201bfbd989e9d8e6ce` |
| v1.46 | 378,215 | `8e1473c6a10352fd34d65c98bfd1b4d3678c3398ad8a57c90c9cd7e6edbfa997` |

### Extending the comparison past the public cutoff

To reproduce the follow-up means at the reviewed commit, add these interim v1.46 sums to the public totals for the corresponding window, then divide by the full count. The December 31 daily fields and weekly summary are outside the calculation. The study week remains open.

| Additional records | Contribution to totals |
|---|---|
| Dec 28–30 · 3 Daily Biomarkers rows | Daily HRV 183 ms, resting HR 148 bpm, daily mean HR 193 bpm, waking weight 689.3 lb |
| Dec 28–30 · 6 Training Blocks | 3 B1 sessions totaling 178 min with 13 running minutes included, 3 LI sessions totaling 145 min with an LI RPE sum of 12 |
| Dec 28–30 · 3 Sleep Log rows | 1,450 min asleep, 1,577 min in bed, overnight HRV 187 ms, sleeping HR 149 bpm, 2 nights ≥460 min |
| Dec 31 · 1 additional wake | 493 min asleep, 521 min in bed, overnight HRV 66 ms, sleeping HR 47 bpm, 1 night ≥460 min |

For example, the 24 public wakes on December 4–27 sum to 11,208 sleep minutes. Adding 1,450 gives 12,658 over 27 nights. Adding 493 gives 13,151 over 28 nights. Means can be checked with these sums. Verifying full distributions and clock times requires the corresponding individual records.

### Measurement and training checks

- Sleep intervals come from overnight notes, using the daily note on November 10. Thirteen clock spans differ from logged time in bed by one minute. Both fields are kept as recorded. Clock endpoints describe the interval and cannot establish exact sleep onset. Efficiency averages nightly sleep minutes divided by logged time in bed. The December 23 and 28 naps are excluded.
- Wearable REM confidence was Low on 27 of 28 baseline nights and 3 of 28 follow-up nights. This review draws no conclusion from sleep stages. A charging problem was reported December 22 and a replacement arrived December 30. The first night on the new device is uncertain. Restricting follow-up to December 4–29 yields 467.35 minutes of sleep, 63.88 ms overnight HRV and 48.35 bpm sleeping HR across 26 wakes. This cannot rule out a device effect.
- Seven-day groups below start on the daily comparison dates. HRV and heart rates are means. B1, LI and run columns are minutes summed over completed sessions. Rest and testing placeholders, naps and separate mobility work do not add formal training minutes. The run column is a subset of B1. For follow-up, the overnight groups in the report begin a day later than these daily groups.

| Seven days | Daily HRV, ms | Resting HR, bpm | Daily mean HR, bpm | Weight, lb | B1 | LI | Run |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nov 5–11 | 66.4 | 46.4 | 61.7 | 226.5 | 385 | 315 | 0 |
| Nov 12–18 | 68.0 | 47.4 | 58.4 | 226.6 | 222 | 170 | 2 |
| Nov 19–25 | 64.1 | 47.0 | 62.0 | 227.1 | 400 | 315 | 15 |
| Nov 26–Dec 2 | 67.6 | 46.7 | 61.6 | 228.2 | 400 | 270 | 15 |
| Dec 3–9 | 64.4 | 47.3 | 62.3 | 228.1 | 405 | 290 | 15 |
| Dec 10–16 | 63.0 | 46.7 | 62.3 | 229.6 | 400 | 320 | 15 |
| Dec 17–23 | 61.6 | 46.7 | 63.1 | 228.8 | 400 | 295 | 15 |
| Dec 24–30 | 62.0 | 48.9 | 63.1 | 229.5 | 403 | 300 | 18 |

## December 31 phone source inventory

Each entry identifies an available private WebP copy. These digests support later matching to those bytes only. They cannot authenticate the handset originals, capture date or account status. The images, private filenames and access links remain unpublished.

| Device week | View | Bytes | SHA-256 of available copy |
|---|---|---:|---|
| W49 | Partial apps | 33,678 | `3c3ce45297294bde88d3edcf269cfced9ff5affb0c8c8d9a0fe7f061e9ce2290` |
| W49 | Partial headline | 48,886 | `32e8fe8029c5b681d353d01afa2842b18368edc9725ff079774b63ee9473f571` |
| W49 | X time | 18,254 | `27b85b3fefaf3790628861817f4ed4ba48ea15ac276299831b5d5257dc8e071e` |
| W49 | X opens | 19,196 | `7ebbaeb00954d90750318d0d016ffe25018ef2f329dd54b24409c5a8826597d9` |
| W50 | Apps | 36,034 | `951c0c2e97d74d819f9b0f67c2fd623d26bfc754258329dbeac67e37cf90f308` |
| W50 | Headline | 49,390 | `f45ee9296e9d56ba7b1e69ca9793d725dbd5b802d4720d13e380044fcfb09ec6` |
| W50 | X time | 18,380 | `aac675e225ba14cd5f080fda3a0559f88fb2a17821ea4f6cf0c41745943f86e3` |
| W50 | X opens | 20,210 | `c9f3c693efea33a7b0df98a289b4873251c2b9d518c136f5eb78105b3849cf61` |
| W51 | Apps | 36,004 | `0d169c68326509515f79a67e42d9eb3ff1d7306c5bceba872258796ea388c0c7` |
| W51 | Headline | 47,728 | `e69bfdc4d3f5be76729ac8cc076b75b0e688cb07f16dd7540625bb21b8de42ab` |
| W51 | X time | 18,310 | `12a1d8c127a0f2260d4ac4d9ae5de4bc7b10e305fa7528c2dfc96266b6fec950` |
| W51 | X opens | 19,416 | `80139833cd966da3599ee006d22beb22910733780504853675822525a6ae0640` |
| W52 | Headline | 50,132 | `7c9b9036211d5077bfd2914424f283af2095081bad3c02f99f8768031481d337` |
| W52 | Balance and Social | 43,878 | `099adc2647a5b7157d03c33d0ecd822307918dbd08629662114a4f47e1a6e1d6` |
| W52 | X time | 17,686 | `d85bfcd228a6e44ef20af8aea681000237fe72000074d243c58a9054044045e1` |
| W52 | X opens | 19,014 | `886e18bd0932f9d9efde5b9d10342d6f8f6a0c7d3a2e45e51865de67e9514359` |
| W52 | ChatGPT time | 21,854 | `c2c08fa5e47f0be38c09691f1b8ea0bdf7494c851724e85e6b1821767fe824f4` |
| W52 | ChatGPT opens | 22,888 | `c1d712d314597a5ec435fe1edd6bf35e3a41f5f13272243eece084b9899f1358` |
| W53 | X time to date | 18,394 | `483daa9ae3c4dc04d2010213f2628620da6e269900bd7330e02f209088a29384` |
| W53 | X opens to date | 18,720 | `b577675861f006cea2853f7070443f957ff0d913518a3d66dfd198d70c0b7a77` |
