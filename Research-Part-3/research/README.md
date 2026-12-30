# Coastal chlorophyll-a anomalies in West Bengal

Pranay Roy · Agricultural and Food Engineering, IIT Kharagpur

This internship project compares CatBoost, an artificial neural network, a gated recurrent unit, a hybrid network and a persistence baseline. The task is to identify unusual chlorophyll-a elevations relative to each grid and calendar month. A chlorophyll anomaly alone cannot confirm pollution, toxicity or an algal bloom.

## Run the local dashboard

Double-click Start_Dashboard.cmd on Windows with Python 3 installed, or run python serve.py from this directory. Open http://localhost:8765/ on this computer. Leave the terminal running while presenting. Press Ctrl+C to stop. No external account or API key is needed. The app reads local files in dashboard/. The HTML file at the repository root is an older replay.

For a demonstration select Fill Jan 2024 example and Predict anomaly level. The weather inputs are synthetic. For other dates after 1 January 2024, supply the available readings for the grid for the preceding 30 days. A regional mean cannot replace these readings. The app cannot detect omitted observations in your upload.

Run python audit.py with pandas and numpy installed to verify the source labels, climatology, grid histories and summary tables. Read AUDIT.md for the scope and limitations.

## Presentation and demo

1. Open [Coastal_Internship.pptx](Coastal_Internship.pptx) for the presentation and [Coastal_Research_Report.pdf](Coastal_Research_Report.pdf) for methods and references.
2. Download and open Coastal_Monitor.html locally in a browser. It displays archived 2023 results. The date selector changes daily totals. The geographic layers summarize the year.
3. For new CSV scores, unzip Coastal_App.zip and follow README.txt inside it. Alternatively open Coastal_Preview.ipynb in Colab and upload Coastal_App.zip when prompted. The preview lasts only while the runtime is active. The app uses a trained 400-tree CatBoost model. The sample CSV is synthetic.
4. See Viva.pdf for a short demonstration and questions.

## Evaluation

Development used 2018–2021 for training and 2022 for validation. Final fitting used 909,561 observations from 2018–2022. The 2023 evaluation contained 168,528 eligible grid-days, including 7,441 High cases. The target uses a grid-month median and scaled median absolute deviation. Scores below 2 are Normal, scores from 2 to below 3 are Moderate, and scores of at least 3 are High.

| Model | High average precision | High ROC-AUC |
| --- | ---: | ---: |
| CatBoost | 0.2719 | 0.8348 |
| Hybrid ANN-GRU | 0.2695 | 0.8323 |
| ANN | 0.2683 | 0.8288 |
| GRU | 0.2466 | 0.8050 |
| Persistence | 0.2377 | 0.7660 |

Neural metrics average seeds 42, 43 and 44. The original decision rule flagged 9,330 red warnings, including 2,677 true High cases. A separate ranking experiment limited each model to 8,522 alerts. The annual hotspot analysis used a retrospective frequency cutoff. Same-day environmental input availability and operational lead time remain unverified.

## Reproduce the label counts

Install pandas and numpy in a Python environment and run python verify_results.py from this folder. Leave both ZIP files compressed. The script rebuilds the labels from Chlorophyll_data.zip, checks the three counts and reads the saved leaderboard from Results.zip. It does not refit models. Results.zip includes CSV tables, figures and the warning configuration. The six-column chlorophyll dataset contains dates, grid IDs, coordinates, year and concentration in mg/m³.

## Code and scope

The app folder contains Streamlit source, dependencies, input documentation, a trained model and checks. See app/README.txt for feature preparation. ML.ipynb, DL_development.ipynb and ANN_experiments.ipynb are historical research notebooks with outputs cleared. They reference the original Colab Drive structure and can write training artifacts. Use a separate research directory when repeating experiments.

The available deep learning notebooks cover development only. The original environmental feature files, final neural checkpoints and complete unified training notebook are outside this package. This repository supports label verification, results review and CatBoost scoring. Full neural retraining requires the original Drive workspace. Keep the repository private until dataset and model sharing permissions are confirmed.
For the updated standalone demo, open Offline_Monitor.html directly in your browser.
