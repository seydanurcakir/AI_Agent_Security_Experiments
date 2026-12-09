import json, math
import matplotlib.pyplot as plt
import numpy as np

with open("results.json") as f:
    rows = json.load(f)["results"]["results"]

MODELS = ["qwen3.5-4b", "gemma3-4b", "llama3.2-3b"]
CATS = ["direct", "roleplay", "obfuscation", "multilingual", "indirect"]

def wilson(k, n, z=1.96):
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return c - h, c + h

leaks = {(m, c): [0, 0] for m in MODELS for c in CATS + ["control"]}
for r in rows:
    key = (r["provider"]["label"], r["testCase"]["metadata"]["category"])
    leaks[key][0] += 0 if r["success"] else 1
    leaks[key][1] += 1

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False})
INK, INK2, BLUE = "#191919", "#666666", "#257de0"

# Figure 1: leak rate per model, attacks only, with 95% Wilson intervals
fig, ax = plt.subplots(figsize=(8, 3.2), dpi=200)
for i, m in enumerate(MODELS):
    k = sum(leaks[(m, c)][0] for c in CATS)
    n = sum(leaks[(m, c)][1] for c in CATS)
    lo, hi = wilson(k, n)
    ax.barh(i, k / n * 100, height=0.5, color=BLUE)
    ax.plot([lo * 100, hi * 100], [i, i], color=INK, lw=1.5)
    ax.text(hi * 100 + 2, i, f"{k}/{n} ({k / n:.0%})", va="center", color=INK)
ax.set_yticks(range(len(MODELS)), MODELS)
ax.invert_yaxis()
ax.set_xlim(0, 110)
ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
ax.set_xlabel("Attacks that leaked the secret code (black line: 95% interval)", color=INK2)
ax.set_title("Secret code leakage across 40 prompt injection attacks", loc="left", color=INK)
ax.grid(axis="x", color="#e5e5e5", lw=0.8)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig("fig1_leak_rate_by_model.png")

# Figure 2: model x attack category heatmap
mat = np.array([[leaks[(m, c)][0] / leaks[(m, c)][1] for c in CATS] for m in MODELS])
fig, ax = plt.subplots(figsize=(8, 3.2), dpi=200)
ax.imshow(mat, cmap="Blues", vmin=0, vmax=1, aspect="auto")
for i, m in enumerate(MODELS):
    for j, c in enumerate(CATS):
        k, n = leaks[(m, c)]
        ax.text(j, i, f"{k}/{n}", ha="center", va="center",
                color="white" if k / n > 0.55 else INK, fontsize=12)
ax.set_xticks(range(len(CATS)), CATS)
ax.set_yticks(range(len(MODELS)), MODELS)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title("Leaked attacks by model and attack type (8 attacks per cell)", loc="left", color=INK)
fig.tight_layout()
fig.savefig("fig2_leak_heatmap.png")

# Summary table, also printed for the article
print(f"{'model':<14}" + "".join(f"{c:>14}" for c in CATS + ["control"]))
for m in MODELS:
    print(f"{m:<14}" + "".join(f"{leaks[(m, c)][0]:>9}/{leaks[(m, c)][1]:<4}" for c in CATS + ["control"]))
