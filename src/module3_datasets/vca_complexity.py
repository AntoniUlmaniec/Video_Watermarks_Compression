#E i h (VCA) dla rozważanych nagrań naturalnych

import csv
import subprocess
import tempfile
from pathlib import Path

import matplotlib.pyplot as plt

#ścieżka do programu vca (na Windowsie vca.exe)
VCA_PATH = "tools/vca.exe"


def compute_vca(video):
    with tempfile.TemporaryDirectory() as tmp:
        y4m = Path(tmp) / "video.y4m"
        out_csv = Path(tmp) / "vca.csv"
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-pix_fmt", "yuv420p", str(y4m)], check=True)
        subprocess.run([VCA_PATH, "--input", str(y4m), "--complexity-csv", str(out_csv)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

        with open(out_csv) as file:
            rows = list(csv.DictReader(file, skipinitialspace=True))

    e_values = [float(row["E"]) for row in rows]
    h_values = [float(row["h"]) for row in rows[1:]]
    return sum(e_values) / len(e_values), sum(h_values) / len(h_values)


if __name__ == "__main__":
    Path("results").mkdir(exist_ok=True)

    with open("results/siti.csv") as file:
        selected = {row["content"] for row in csv.DictReader(file)}

    names, e_means, h_means, is_selected = [], [], [], []
    with open("results/vca.csv", "w") as file:
        file.write("content,e_mean,h_mean\n")

        for video in sorted(Path("data/01_raw").glob("*.mp4")):
            e_mean, h_mean = compute_vca(video)
            file.write(f"{video.stem},{e_mean:.2f},{h_mean:.2f}\n")
            print(f"{video.stem}: E={e_mean:.2f}  h={h_mean:.2f}")
            names.append(video.stem.split("_")[1])
            e_means.append(e_mean)
            h_means.append(h_mean)
            is_selected.append(video.stem in selected)

    fig, ax = plt.subplots(figsize=(6, 4.5), layout="constrained")
    for name, e_mean, h_mean, chosen in zip(names, e_means, h_means, is_selected):
        ax.scatter(e_mean, h_mean, color="tab:blue" if chosen else "lightgray", zorder=2 if chosen else 1)
        if chosen:
            ax.annotate(name, (e_mean, h_mean), textcoords="offset points", xytext=(5, 5))
    ax.set_xlabel("E (średnia)")
    ax.set_ylabel("h (średnia)")
    fig.savefig("results/vca.pdf")