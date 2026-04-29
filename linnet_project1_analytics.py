"""
Linnet Logistics Canada -- Project 1
Freight Cost & Transit Time Analysis: Baby Formula & Infant Nutrition
Author: Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
GitHub: github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
SEED=1704
rng=np.random.default_rng(SEED)

months=np.arange(1,25)
contract=2300
seasonal_cost=110*np.sin(2*np.pi*(months-1)/12)
cost=(contract+seasonal_cost+rng.normal(0,85,24)).clip(1600)

base_tt=21.0
tt=(base_tt+2.2*np.sin(2*np.pi*(months-4)/12)+rng.normal(0,1.1,24)).clip(12)

peak_cost_m=int(np.argmax(cost))+1; peak_cost=int(cost[np.argmax(cost)])
trough_cost_m=int(np.argmin(cost))+1; trough_cost=int(cost[np.argmin(cost)])
tt_peak_m=int(np.argmax(tt))+1; tt_peak=round(float(tt[np.argmax(tt)]),1)
print(f"Cost peak M{peak_cost_m}=${peak_cost} | trough M{trough_cost_m}=${trough_cost} | TT peak M{tt_peak_m}={tt_peak}d")

fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150,sharex=True)
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months,cost,color=TEAL,linewidth=2,marker="o",markersize=3)
ax1.axhline(contract,color=RED,linestyle="--",linewidth=1.2,label=f"Contract ${contract:,}/TEU")
ax1.set_ylabel("Freight Cost (CAD/TEU)",color=SLATE); ax1.legend(fontsize=8)
ax1.set_title("Linnet Logistics Canada -- Freight Cost & Transit Time: Baby Formula",
              color=NAVY,fontweight="bold",fontsize=10)
ax2.plot(months,tt,color=AMBER,linewidth=2,marker="s",markersize=3)
ax2.set_ylabel("Transit Time (days)",color=SLATE); ax2.set_xlabel("Month",color=SLATE)
ax2.axhline(base_tt,color=RED,linestyle="--",linewidth=1.2,label=f"Base TT {base_tt}d")
ax2.legend(fontsize=8)
plt.tight_layout()
plt.savefig("chart_p1.png",dpi=150,bbox_inches="tight")
plt.close()
print("chart_p1.png saved.")
