import pandas as pd
import numpy as np
from pathlib import Path
FEATURES="""sst_celsius wind_speed_m_s precipitation_mm_day air_temperature_celsius relative_humidity_percent month_sin month_cos longitude latitude chl_previous chl_days_since_last chl_mean_7d chl_median_7d chl_count_7d chl_median_14d chl_count_14d chl_median_30d chl_previous_z chl_mean_7d_z chl_median_7d_z chl_median_14d_z chl_median_30d_z""".split()
H=0.12500000000000003
A=0.15000000000000002
def load():
    from catboost import CatBoostClassifier
    model=CatBoostClassifier()
    model.load_model(str(Path(__file__).with_name('Final_CatBoost_Model.cbm')))
    if model.tree_count_!=400 or list(model.feature_names_)!=FEATURES or list(map(int,model.classes_))!=[0,1,2]:
        raise ValueError('Model schema does not match the research configuration.')
    return model

def prepare(data):
    if not 0<len(data)<=200000: raise ValueError('Provide 1 to 200,000 rows.')
    missing=[k for k in FEATURES if k not in data]
    if missing: raise ValueError('Missing columns — '+', '.join(missing))
    x=data[FEATURES].apply(pd.to_numeric,errors='raise').astype('float32')
    if np.isinf(x.to_numpy()).any() or x[FEATURES[:9]+['chl_count_7d','chl_count_14d']].isna().any().any():
        raise ValueError('Check missing environmental fields, location, month, counts and infinite values.')
    if not (x.longitude.between(86.5,89.5)&x.latitude.between(21,22.2)).all(): raise ValueError('Coordinates outside study window.')
    if not np.allclose(x.month_sin**2+x.month_cos**2,1,atol=.002):raise ValueError('Check cyclic month encoding.')
    for k,v in [('chl_count_7d',7),('chl_count_14d',14)]:
        if not (x[k].between(0,v)&(x[k]%1==0)).all():raise ValueError('Check '+k)
    if (x.chl_count_7d>x.chl_count_14d).any():raise ValueError('Check window counts.')
    return x

def classify(p):
    return np.where(p[:,2]>=H,2,np.where(p[:,1]+p[:,2]>=A,1,0))

def score(model,data):
    x=prepare(data)
    p=np.asarray(model.predict_proba(x))
    if p.shape!=(len(x),3) or not np.isfinite(p).all() or not np.allclose(p.sum(axis=1),1) or (p<0).any():raise ValueError('Invalid model scores.')
    r=x[['longitude','latitude']].copy()
    r.insert(0,'source_row',np.arange(1,len(x)+1))
    r[['P_Normal','P_Moderate','P_High']]=p
    r['Predicted_Class']=classify(p)
    r['Warning']=r.Predicted_Class.map({0:'Green',1:'Yellow',2:'Red'})
    return r
