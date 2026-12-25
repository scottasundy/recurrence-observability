"""Plot the recorded site-0 values from both exact orbits."""

from pathlib import Path
import csv
import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
from itertools import groupby

here = Path(__file__).resolve().parent
with (here / "data/witness-traces.csv").open() as f:
    rows = list(csv.DictReader(f))
fig, ax = plt.subplots(figsize=(12, 3.42), dpi=160)
fig.subplots_adjust(0, 0, 1, 1)
ax.set(xlim=(-7.2, 27.5), ylim=(-0.6, 5.3))
ax.axis("off")
ink = "#173348"
ax.text(
    -6.4,
    4.32,
    "Two physical periods, one visible pattern",
    fontsize=20,
    color=ink,
    weight="bold",
)
ax.text(
    -6.4,
    3.68,
    "Block width counts updates. The number inside is the observed angle code.",
    fontsize=12,
    color="#475e70",
)
for y, case in [(2.15, 64), (0.7, 5231)]:
    values = [r["site0"] for r in rows if int(r["start"]) == case]
    ax.text(
        -6.4,
        y + 0.42,
        str(len(values)) + " updates",
        va="center",
        fontsize=13,
        color=ink,
        weight="bold",
    )
    x = 0
    for name, run in groupby(values):
        width = len(list(run))
        ax.add_patch(
            Rectangle(
                (x, y),
                width,
                0.84,
                facecolor={"1": "#007469", "7": "#b8441e", "0": "#355470"}[name],
                edgecolor="white",
                lw=1.5,
            )
        )
        ax.text(
            x + width / 2,
            y + 0.42,
            name,
            ha="center",
            va="center",
            color="white",
            fontsize=14,
            weight="bold",
        )
        x += width
ax.text(
    -6.4,
    -0.13,
    "Both change-only records repeat 1, 0, 7, 0. Timing distinguishes these two histories.",
    fontsize=12,
    color=ink,
)
fig.savefig(here / "event-cycles.png", facecolor="white")
