# Topic 2 submission guide

**ML-based detection of coastal water quality anomalies using satellite data**

The study uses chlorophyll-a as a water quality indicator in coastal West Bengal over 2018–2023. The brief gives Odisha–Tamil Nadu as an example. The results apply to the sampled West Bengal grids only.

| Brief | Evidence and limits |
| --- | --- |
| Data and preparation | Chlorophyll_data.zip contains 1,082,700 observations. The environmental predictors are documented in ML.ipynb. Supply the original extraction scripts, product identifiers, quality filters, resampling choices and environmental files for full reproduction. |
| Exploratory analysis | Run python explore.py with pandas, numpy and matplotlib. Chlorophyll_summary.csv uses available training values. Chlorophyll_heatmap.png and Chlorophyll_correlations.csv use complete rows in 2018–2022. Previous and current readings have Spearman correlation 0.840. Repeated measurements share location and season, so this is descriptive. |
| Labels | verify_results.py reconstructs grid-month medians, MAD and three classes. Thresholds 2 and 3 apply to positive robust deviations. The reference is a satellite-derived label. Independent field validation remains open. |
| Training and evaluation | ML.ipynb and development notebooks cover model experiments. See README.md for the time split and AUDIT.md for reproducibility limits. Run python audit.py with pandas and numpy. |
| Classification maps | Results.zip section 04 includes observed and predicted green, yellow and red maps. Grey indicates missing observations. Maximum-coverage snapshots illustrate single dates. |
| High-risk zones | Section 04 includes hotspot maps. The observed 2023 90th percentile defines relative risk retrospectively. Of 275 flagged grids, 112 matched observed hotspots. |
| Monthly and seasonal patterns | Section 05 reports frequencies among observed grid-days. September had 14.04% High versus April at 0.42%. Only 18.09% of monsoon grid-days were observed. |
| Warning framework | Section 06 simulates actions. Red recall is 35.98% for High grid-days. Same-day inputs have unverified availability. No future lead time was demonstrated. |
| Delivery | See the report, slides, Viva.pdf, dashboard, model and notebooks. Include original source metadata and citations in the final handoff. |

For the demo, use the saved original CatBoost decision rule. Argmax produced zero Moderate predictions. The separate annual top 8,522 ranking comparison is retrospective and cannot allocate a daily alert budget in advance. Do not tune thresholds on 2023.
