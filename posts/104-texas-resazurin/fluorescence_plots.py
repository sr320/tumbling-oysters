"""Plot resazurin fluorescence time courses for post 104 (Texas oysters).

Reads the Synergy HTX exports in data/ and writes images/resazurin_fluorescence.png.
Seed: plates T_0/T_01/T_02/T_03_ts, rows A-B = 24 oysters, C1-C5 = blanks.
Adults: aliquots from 6 cups, row A = 1 h (T_01_tA), row B = 2 h (T_02_tA),
row C = 2.5 h (T_02.5_tA); each row taken from the read made at that time.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "xtick.labelsize": 7,
    "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlelocation": "left", "xtick.direction": "out", "ytick.direction": "out",
    "savefig.dpi": 400, "savefig.bbox": "tight",
})


def read_plate(path):
    lines = path.read_text().splitlines()
    i = [k for k, l in enumerate(lines) if l.strip().startswith("1\t2")][0]
    rows = {}
    for l in lines[i + 1:i + 9]:
        f = l.split("\t")
        rows[f[0]] = [int(x) for x in f[1:13]]
    return pd.DataFrame(rows, index=range(1, 13)).T


seed_files = {0: "T_0_ts.txt", 1: "T_01_ts.txt", 2: "T_02_ts.txt", 3: "T_03_ts.txt"}
S = {t: read_plate(DATA / f) for t, f in seed_files.items()}
wells = np.array([np.r_[S[t].loc["A"].values, S[t].loc["B"].values] for t in S]).T
blank = np.array([S[t].loc["C", 1:5].mean() for t in S])
ts = list(S)

adult = [(1, "T_01_tA.txt", "A"), (2, "T_02_tA.txt", "B"), (2.5, "T_02.5_tA.txt", "C")]
A = np.array([read_plate(DATA / f).loc[r, 1:6].values for _, f, r in adult]).T
ta = [a[0] for a in adult]

BLUE, LBLUE, GREY, ORANGE = "#1F4E79", "#9DB4C7", "#6B6B6B", "#C2410C"
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0))

for w in wells:
    a1.plot(ts, w / 1000, color=LBLUE, lw=0.7, alpha=0.8)
med = np.median(wells, 0) / 1000
a1.plot(ts, med, color=BLUE, lw=2, marker="o", ms=5)
a1.plot(ts, blank / 1000, color=GREY, lw=1.2, ls="--", marker="s", ms=4)
a1.annotate("Median\n(n = 24 wells)", (3, med[-1]), xytext=(6, 0), textcoords="offset points",
            va="center", fontsize=8, color=BLUE)
a1.annotate("Blank", (3, blank[-1] / 1000), xytext=(6, 0), textcoords="offset points",
            va="center", fontsize=8, color=GREY)
a1.set_xlabel("Time (h)")
a1.set_ylabel("Fluorescence (×1000 RFU)")
a1.set_title("Seed (1–2 mm), one per well")
a1.set_xticks(ts)
a1.set_xlim(-0.15, 3.9)
a1.margins(y=0.04)

for i, c in enumerate(A):
    focal = i == 3
    a2.plot(ta, c, color=ORANGE if focal else GREY, lw=2 if focal else 1, marker="o",
            ms=5 if focal else 4, alpha=1 if focal else 0.8)
a2.annotate("column 4", (ta[-1], A[3, -1]), xytext=(6, 0), textcoords="offset points",
            va="center", fontsize=8, color=ORANGE)
a2.annotate("other\n5 cups", (ta[-1], np.median(np.delete(A, 3, 0)[:, -1])), xytext=(6, 0),
            textcoords="offset points", va="center", fontsize=8, color=GREY)
a2.set_yscale("log")
a2.yaxis.set_major_locator(FixedLocator([1000, 2000, 5000, 10000, 20000]))
a2.yaxis.set_minor_locator(NullLocator())
a2.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v / 1000:g}k"))
a2.set_ylim(700, 25000)
a2.set_xlabel("Time (h)")
a2.set_ylabel("Fluorescence (RFU, log scale)")
a2.set_title("Adults (20–40 mm), one per cup")
a2.set_xticks(ta)
a2.set_xlim(0.85, 3.05)

for ax, letter in ((a1, "a"), (a2, "b")):
    ax.text(-0.18, 1.02, letter, transform=ax.transAxes, fontweight="bold", fontsize=10, va="bottom")

fig.tight_layout()
(HERE / "images").mkdir(exist_ok=True)
fig.savefig(HERE / "images" / "resazurin_fluorescence.png")
