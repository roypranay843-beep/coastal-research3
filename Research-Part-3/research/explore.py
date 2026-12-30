"""Exploratory analysis on training years only. Run from this directory."""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
a = pd.read_csv("Chlorophyll_data.zip", parse_dates=["date"])
a = a[a.date.dt.year.between(2018,2022)].sort_values(["grid_id","date"])
assert len(a)==913512 and not a.duplicated(["grid_id","date"]).any()
a = a.set_index("date")
v = "chlorophyll_a_mg_m3"
g = a.groupby("grid_id", sort=False)[v]
x = pd.DataFrame({"Chl-a today":a[v], "Previous":g.shift(1),
                  "Gap (days)":a.index.to_series().groupby(a.grid_id).diff().dt.days})
for n in [7,14,30]:
    r = g.rolling(f"{n}D",closed="left",min_periods=1).median()
    assert r.index.droplevel(0).equals(a.index)
    x[f"{n}d median"]=r.to_numpy()
x.describe().to_csv("Chlorophyll_summary.csv")
x=x.dropna()
c=x.corr(method="spearman")
c.to_csv("Chlorophyll_correlations.csv")
fig,ax=plt.subplots(figsize=(8,7))
ax.imshow(c,cmap="RdBu",vmin=-1,vmax=1)
for (i,j),value in np.ndenumerate(c.to_numpy()):
    ax.text(j,i,f"{value:.2f}",ha="center",va="center",color="white" if abs(value)>.56 else "#162337")
ax.set_xticks(range(len(c)),c.columns,rotation=30,ha="right")
ax.set_yticks(range(len(c)),c.columns)
ax.set_title("Chlorophyll-a and recent observations",fontsize=16,pad=30)
ax.text(.5,1.02,f"2018–2022   /   {len(x):,} complete grid-days   /   Spearman correlation",transform=ax.transAxes,ha="center")
fig.text(.5,.02,"Medians use earlier readings at the same grid. Today’s measurement is for analysis only.",ha="center",fontsize=9)
fig.tight_layout(rect=[0,.06,1,1])
fig.savefig("Chlorophyll_heatmap.png",dpi=180)
print(c.round(3))
