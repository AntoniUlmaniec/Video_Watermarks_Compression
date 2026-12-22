#poprawiony wykres SI i TI

import matplotlib.pyplot as plt
import pandas as pd

NAMES = {"dinnerscene": "DinnerScene", "freeway": "Freeway", "rollercoasterpassengers": "RollerCoaster",
         "foodmarket": "FoodMarket", "tunnelflag": "TunnelFlag", "dragons": "SintelDragons"}

candidates = pd.read_csv("results/siti_candidats.csv")
selected = pd.read_csv("results/siti.csv")

fig, ax = plt.subplots(figsize=(4, 3.5), layout="constrained")
ax.scatter(candidates["si_mean"], candidates["ti_mean"], color="lightgray", label="odrzucone")
ax.scatter(selected["si_mean"], selected["ti_mean"], color="tab:blue", label="wybrane")

for i, row in selected.iterrows():
    name = NAMES[row["content"].split("_")[1]]
    offset = {"FoodMarket": (-70, -3), "TunnelFlag": (-62, -3)}.get(name, (5, 5))
    ax.annotate(name, (row["si_mean"], row["ti_mean"]), textcoords="offset points", xytext=offset)

ax.set_xlim(0, 110)
ax.set_ylim(0, 60)
ax.set_xlabel("SI (średnia)")
ax.set_ylabel("TI (średnia)")
ax.legend(loc="upper left")
fig.savefig("results/siti_selection.pdf")