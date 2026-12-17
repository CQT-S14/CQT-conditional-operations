"""T-gate teleportation before/after correcting q3's drive frequency.

Counts copied from hardware jobs 72651, 72711 and 72714. Reads and changes no notebook.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# (measured 1s on the teleported qubit, shots)
VISITS = [
    ("Original\n(1st run)", 724 + 733 + 110 + 111, 3000, False),
    ("q3 corrected\n(1st run)", 240 + 223 + 51 + 42, 3000, True),
    ("q3 corrected\n(2nd run)", 259 + 42 + 271 + 42, 3000, True),
    ("Original\nrestored", 711 + 689 + 123 + 118, 3000, False),
]
LATER = [
    ("Old correction\n(−389 kHz)\njob 72711", 4691, 10000, False),
    ("Re-measured\n(−809 kHz)\njob 72714", 2624, 10000, True),
]
BLUE, GRAY, INK, MUTED = "#2a78d6", "#a3a29c", "#1f1f1d", "#5f5e59"
IDEAL = 100 * np.sin(np.pi / 8) ** 2

plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": MUTED,
                     "xtick.color": INK, "ytick.color": MUTED})
fig, axes = plt.subplots(1, 2, figsize=(11, 5), sharey=True, layout="constrained",
                         gridspec_kw={"width_ratios": [4, 2.3]})
for ax, rows, title in ((axes[0], VISITS, "Same job, only q3's frequency changed (72651, 13:12)"),
                        (axes[1], LATER, "Two hours later, after q3 drifted")):
    for i, (_, ones, shots, good) in enumerate(rows):
        p = ones / shots
        ax.bar(i, 100 * p, width=.5, color=BLUE if good else GRAY, zorder=2)
        ax.errorbar(i, 100 * p, yerr=196 * np.sqrt(p * (1 - p) / shots), color=INK,
                    capsize=4, lw=1.2, zorder=3)
        ax.text(i, 100 * p + 3, f"{p:.1%}", ha="center", weight="bold")
    ax.axhline(IDEAL, color=INK, ls="--", lw=1.2, zorder=4)
    ax.set_xticks(range(len(rows)), [r[0] for r in rows])
    ax.set_xlim(-.5, len(rows) - .5)
    ax.set_title(title, loc="left", fontsize=10.5, color=MUTED)
    ax.grid(axis="y", color="#e6e5e0", lw=.8, zorder=0)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0)
axes[0].set(ylim=(0, 68), ylabel="Teleported qubit measured as 1 (%)")
handles = [plt.Rectangle((0, 0), 1, 1, color=GRAY), plt.Rectangle((0, 0), 1, 1, color=BLUE),
           plt.Line2D([], [], color=INK, ls="--")]
fig.legend(handles, ["q3 off-frequency (original or outdated setting)", "q3 correction freshly measured",
                     f"Ideal ({IDEAL:.1f}%)"], loc="outside lower center", ncols=3, frameon=False)
fig.suptitle("Correcting q3's drive frequency moves T-gate teleportation toward ideal",
             x=.01, ha="left", weight="bold", fontsize=13)
out = Path(__file__).with_name("tgate_teleportation_q3_correction.png")
fig.savefig(out, dpi=180, facecolor="white")
print(out)
