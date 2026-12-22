#poprawiony wykres E i h

import csv

import matplotlib.pyplot as plt

NAMES = {"dinnerscene": "DinnerScene", "freeway": "Freeway", "rollercoasterpassengers": "RollerCoaster",
         "foodmarket": "FoodMarket", "tunnelflag": "TunnelFlag", "dragons": "SintelDragons"}

OFFSETS = {"DinnerScene": (-25, 10), "FoodMarket": (1, 8), "Freeway": (-45, -2), "RollerCoaster": (6, -6), "SintelDragons": (-32, 9), "TunnelFlag": (-55, -3)}

if __name__ == "__main__":
    with open("results/siti.csv") as file:
        selected = {row["content"] for row in csv.DictReader(file)}
    with open("results/vca.csv") as file:
        rows = list(csv.DictReader(file))

    chosen = [row for row in rows if row["content"] in selected]
    rejected = [row for row in rows if row["content"] not in selected]

    fig, ax = plt.subplots(figsize=(4, 3.5), layout="constrained")
    ax.scatter([float(r["e_mean"]) for r in rejected], [float(r["h_mean"]) for r in rejected],
               color="lightgray", label="odrzucone")
    ax.scatter([float(r["e_mean"]) for r in chosen], [float(r["h_mean"]) for r in chosen],
               color="tab:blue", label="wybrane")
    for row in chosen:
        name = NAMES[row["content"].split("_")[1]]
        ax.annotate(name, (float(row["e_mean"]), float(row["h_mean"])),
                    textcoords="offset points", xytext=OFFSETS.get(name, (5, 5)), fontsize=9)
    ax.set_xlim(0, 180)
    ax.set_ylim(0, 180)
    ax.set_xlabel("E (średnia)")
    ax.set_ylabel("h (średnia)")
    ax.legend()
    fig.savefig("results/vca.pdf")