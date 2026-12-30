Coastal monitor | Python 3.12
Run from the extracted folder:
python -m pip install -r requirements.txt
python checks.py
python -m streamlit run app.py --server.address 127.0.0.1

The included Colab notebook offers a temporary private preview. Upload the original ZIP when prompted. Keep the runtime connected. For a private hosted deployment, use app.py as the entry point and include all files. Do not publish model weights without permission.

The date picker only changes the 2023 daily summary. The geographic layers are annual. New scores use the actual CatBoost model and a separate input CSV. Extra columns are ignored. source_row is one-based, excluding the header. The example is synthetic. Inputs must already be computed by the research pipeline. Use Celsius, m/s, mm/day, humidity percent, decimal degrees and chlorophyll in mg/m3. Month angle = 2*pi*month/12. Use strictly prior same-grid history. Standardized chlorophyll summaries use (summary - target grid-month median)/(1.4826 * MAD) with the training climatology. Leave unavailable history blank, keep counts numeric. Never substitute target-day chlorophyll. Raw satellite raster processing, data acquisition and advance forecasting are outside this app.
Class 2 when High score >= 0.12500000000000003, else class 1 when Moderate + High >= 0.15000000000000002, else 0. Thresholds from the ML notebook. No calibrated health or ecological claims.
