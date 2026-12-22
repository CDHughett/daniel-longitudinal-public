# Reproduce a result: Overnight HRV baseline

**Historical replay, not a prospective forecast.** How far off would we have been if, on each wake date, we had predicted that the next wake date's overnight heart-rate variability (HRV) would be the same?

## Run it

From the current repository in a full Git clone, with Python 3.10 or newer and no third-party packages:

```sh
python tools/replay_sleep_hrv.py
```

The script reads `data/sleep_longitudinal_v1.csv` from frozen release commit `92126e1cc882c3822d9e03b30b11cfc1d30b4fbb` (`v1.1.0`), not from the current checkout. If you have a shallow clone, run `git fetch origin tag v1.1.0`. If you downloaded the [frozen release ZIP](../releases/v1.1.0.md) separately, you can also run the script from a current checkout or download of the repository and pass the original extracted CSV:

```sh
python tools/replay_sleep_hrv.py --csv /path/to/extracted/data/sleep_longitudinal_v1.csv
```

Both routes check the exact CSV bytes before scoring. The [archived release](https://doi.org/10.5281/zenodo.22759132) predates this example; the script is on the current branch, not in the frozen ZIP.

## What counts

- Use the canonical sleep file's `hrv_ms`, the overnight value assigned to a wake date. Do not substitute Daily Biomarkers HRV or a spot reading.
- Predict a target wake date using the value from exactly one calendar day earlier. Skip a target if either value is missing or if the previous wake date is absent. Do not carry forward across a gap, fill missing values, smooth the series, or fit anything.
- Compare the prediction with that target's recorded overnight HRV. The absolute difference is the error in milliseconds. No health or training outcome is scored.

## Expected output

```text
Historical replay: previous-day overnight HRV (v1.1.0)
Targets: 216 (2026-02-10 through 2026-09-13)
Mean absolute error: 8.45 ms
Median absolute error: 7.00 ms
Absolute error within 10 ms (inclusive): 141/216
```

The 217 wake-date rows begin on February 9, 2026; the first row supplies an input but has no eligible prior day itself. The 216 comparisons overlap in time and come from one person. The mean is a descriptive error for this replay, not evidence of a useful clinical threshold, a causal effect, or performance on future data. Any model comparison should use the same eligible dates and only inputs available by the time of each prediction. This example does not enter the [registered prediction tracker](../../data/model_error/README.md).
