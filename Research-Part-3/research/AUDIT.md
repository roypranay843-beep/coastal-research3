# Research audit

The project addresses retrospective satellite chlorophyll-a anomaly detection in coastal West Bengal. It has a classification model, comparisons, seasonal results, hotspot maps and a warning demonstration. The target measures relative elevation in chlorophyll-a. It does not diagnose toxicity or pollution.

## Checks reproduced from available records

- The master file has 1,082,700 unique grid-day observations. The 2018–2022 reference has 14,461 eligible grid-month pairs. The split gives 909,561 eligible training records and 168,528 evaluation records.
- The 2023 totals were 153,031 Normal, 8,056 Moderate and 7,441 High. Grid-level High frequencies and daily High counts match the result tables. All 1,238 embedded grid histories match the source.
- The 12 saved confusion matrices reproduce accuracy, balanced accuracy and macro F1. Model averages and the 8,522-alert arithmetic reconcile. Raw per-row prediction scores are missing from this package, so the audit checks AP aggregation only.
- The annual analysis detected 112 of 123 hotspots with 163 false flags. The hotspot cutoff came from the 2023 observed distribution. It is descriptive and would need to be fixed in advance for future validation.
- The original CatBoost warning rule produced 9,330 red warnings, of which 2,677 were correct. The separate fixed budget detected 2,566 High observations, only 25 more than persistence. Argmax predicted zero Moderate cases.
- Browser scoring agreed with an independent calculation from the model binary to within 3.4e-16 on 100 synthetic inputs. A date-window test excluded same-day and future readings.

## Limitations and interpretation

1. CatBoost led the main leaderboard on High AP (0.2719). A separate reported ablation without environmental predictors reached 0.2881. Include this exception in presentations. Further model selection needs a later independent period.
2. Annual hotspot recall of 91.06% is compatible with daily red recall of 35.98%. The denominators differ. The original rule missed 76.46% of Moderate cases as a distinct class.
3. Monsoon coverage was 18.09% of possible grid-days. The seasonal ratios describe available samples and cannot establish causation.
4. Same-day environmental inputs and unknown release delays prevent a verified forecasting claim. Regional means cannot supply missing grid histories. No 2024–2026 model evaluation was supplied.
5. Full reproduction requires the satellite extraction and quality-control scripts, environmental inputs, complete neural training notebooks, nine neural checkpoints and row-level scores. These were unavailable for this review. No retraining or field validation was performed.
