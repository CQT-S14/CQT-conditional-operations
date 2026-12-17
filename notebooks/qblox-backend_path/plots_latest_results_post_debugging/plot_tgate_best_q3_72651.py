"""T-gate plot in the BEST_SETUP notebook format, for the best q3-corrected run.

Job 72651, first q3-only visit (q3 drive -386,809 Hz), 3,000 shots. Counts copied
from Qblox_Q34_root_cause_hardware_results.ipynb. Reads and changes no notebook.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Key order: feedback, teleported, local
joint = {"0 0 0": 1121, "0 1 0": 240, "1 1 0": 223, "1 0 0": 979,
         "0 0 1": 185, "0 1 1": 51, "1 0 1": 159, "1 1 1": 42}
shots = sum(joint.values())
assert shots == 3000
p1 = np.array([sum(n for k, n in joint.items() if k.split()[i] == "1") / shots for i in (1, 2)])
ideal = np.sin(np.pi / 8) ** 2
sigma = np.sqrt(p1 * (1 - p1) / shots)
print("teleported, local:", p1)

fig, ax = plt.subplots(figsize=(7, 4), constrained_layout=True)
ax.bar(["Teleported (wire 0)", "Local H–T–H (wire 2)"], p1, width=.5, color=["tab:pink", "tab:cyan"])
ax.errorbar(range(2), p1, yerr=3 * sigma, fmt="none", ecolor="black", capsize=8, label="±3 binomial SE")
ax.axhline(ideal, color="black", linestyle="--", label=f"Ideal sin²(π/8) = {ideal:.3f}")
# Same y-range as the job 72711 plot, so the two can be compared by eye.
ax.set(title=f"Qblox T-gate teleportation · {shots} shots · q3 corrected (job 72651)",
       ylabel="Measured P(1)", ylim=(0, .58), xlim=(-.5, 1.5))
ax.legend()
out = Path(__file__).with_name("tgate_teleportation_best_q3_72651.png")
fig.savefig(out, dpi=180)
print(out)
