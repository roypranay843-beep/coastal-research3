from verify_results import *
import json
assert len(a)==1082700 and len(ref)==14461
assert len(train.join(ref,on=keys,how='inner'))==909561
assert len(test)==168528 and test.date.nunique()==267
hist=json.loads((root/'dashboard/history.json').read_text())
assert len(hist)==1238
for (k,m),row in ref.iterrows():
    np.testing.assert_allclose(hist[k][2][str(m)],[row.center,row.mad])
print('Reference baselines verified')
with zipfile.ZipFile(root/'Results.zip') as zf:
    assert zf.testzip() is None
    def read(prefix):
        return pd.read_csv(zf.open(next(k for k in zf.namelist() if k.split('/')[-1].startswith(prefix))))
    g=read('Annual_Grid_Statistics').set_index('grid_id')
    q=test.groupby('grid_id').class_id
    assert (g.Observations.sort_index()==q.size()).all()
    np.testing.assert_allclose(g.Actual_High_pct.sort_index(),test.class_id.eq(2).groupby(test.grid_id).mean()*100)
    g=g[g.Observations>=30]
    t=g.Actual_High_pct.quantile(.9)
    truth=g.Actual_High_pct>=t
    flags=g.Predicted_High_pct>=t
    print('Hotspots',t,truth.sum(),flags.sum(),(truth&flags).sum())
    assert (len(g),truth.sum(),flags.sum(),(truth&flags).sum())==(1208,123,275,112)
    d=read('Daily_Warning_Summary').fillna(0)
    d.index=pd.to_datetime(d.date)
    assert len(d)==365
    assert (d.Green+d.Yellow+d.Red==d.Available_Grids).all()
    np.testing.assert_array_equal(d.Actual_High,test.class_id.eq(2).groupby(test.date).sum().reindex(d.index,fill_value=0))
    m=read('Monthly_Warning_Summary')
    for k in ['Green','Red','Yellow','Actual_High','Correct_Red']:
        np.testing.assert_array_equal(d.groupby(d.index.month)[k].sum(),m[k])
    print('Warning totals',d.Red.sum(),d.Correct_Red.sum())
    conf=read('All_Confusion')
    metrics=read('Individual_Classification_Metrics')
    for r in metrics.itertuples():
        order=['Normal','Moderate','High']
        c=conf[(conf.Model==r.Model)&(conf.Seed==r.Seed)].pivot(index='Actual',columns='Predicted',values='Count').loc[order,order].values
        n=c.sum(1)
        np.testing.assert_array_equal(n,[153031,8056,7441])
        np.testing.assert_allclose([c.trace()/c.sum(),(c.diagonal()/n).mean(),(2*c.diagonal()/(n+c.sum(0))).mean()],[r.Accuracy,r.Balanced_Accuracy,r.Macro_F1])
    print('Verified classification matrices',len(metrics))
    perf=read('Unified_Individual_Performance')
    for r in table.itertuples():
        rows=perf[perf.Model==r.Model]
        np.testing.assert_allclose([rows.High_AP.mean(),rows.Budget_Recall.mean()],[r.High_AP_Mean,r.Budget_Recall_Mean])
        assert (rows.Detected_High+rows.False_Alarms==8522).all()
    print('Leaderboard arithmetic verified')
# Check every embedded time series against the original dates and values.
for k,part in a.sort_values('date').groupby('grid_id'):
    if k not in hist: continue
    cut=pd.Timestamp('2022-12-02')
    expected=pd.concat([part[part.date<cut].tail(1),part[part.date>=cut]])
    days=(expected.date-pd.Timestamp('1970-01-01')).dt.days
    np.testing.assert_array_equal(days,np.array(hist[k][3])[:,0])
    np.testing.assert_allclose(expected[v],np.array(hist[k][3])[:,1])
print('All embedded grid histories match source data')
