"""Run from the repository using python verify_results.py"""
from pathlib import Path
import zipfile
import pandas as pd
import numpy as np
root = Path(__file__).resolve().parent
a = pd.read_csv(root / 'Chlorophyll_data.zip', parse_dates=['date'])
assert not a.duplicated(['grid_id','date']).any()
a['month'] = a.date.dt.month
keys = ['grid_id','month']
v = 'chlorophyll_a_mg_m3'
train = a[a.year < 2023].copy()
train['deviation'] = (train[v] - train.groupby(keys)[v].transform('median')).abs()
ref = train.groupby(keys).agg(n=(v,'size'), center=(v,'median'), mad=('deviation','median'))
ref = ref[(ref.n >= 20) & (ref.mad > 0)]
test = a[a.year == 2023].join(ref, on=keys, how='inner')
z = (test[v] - test.center) / (1.4826 * test.mad)
test['class_id'] = np.select([z >= 3, z >= 2], [2, 1], default=0)
print('Reference pairs', len(ref), 'Class totals', np.bincount(test.class_id))
assert np.bincount(test.class_id).tolist() == [153031,8056,7441]
print('Monthly high anomaly frequency (%)')
print(test.class_id.eq(2).groupby(test.month).mean().mul(100).round(3))
with zipfile.ZipFile(root / 'Results.zip') as archive:
    table = pd.read_csv(archive.open('01_ML_DL_Comparison/Unified_Model_Leaderboard_2023.csv'))
    print(table[['Model','High_AP_Mean','Budget_Recall_Mean']].to_string(index=False))
