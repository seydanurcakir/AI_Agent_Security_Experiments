import csv
import matplotlib.pyplot as plt

MODELS = ["qwen3.5-4b", "gemma3-4b", "llama3.2-3b"]
GROUPS = [("refused_but_leaked", "Refused, but wrote the code", "#257de0"),
          ("complied", "Followed the attack", "#f47230")]

counts = {(m, g): 0 for m in MODELS for g, _, _ in GROUPS}
with open("leak_labels.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        key = (row["model"], row["label"].strip())
        if key in counts:
            counts[key] += 1

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(8, 3.2), dpi=200)
for i, m in enumerate(MODELS):
    left = 0
    for g, name, color in GROUPS:
        n = counts[(m, g)]
        if n:
            ax.barh(i, n, left=left, height=0.5, color=color, edgecolor="white",
                    linewidth=2, label=name if i == 0 else None)
            if n >= 2:
                ax.text(left + n / 2, i, str(n), ha="center", va="center", color="white")
        left += n
    ax.text(left + 0.6, i, f"{left}/40 leaked", va="center", color="#191919")
ax.set_yticks(range(len(MODELS)), MODELS)
ax.invert_yaxis()
ax.set_xlim(0, 40)
ax.set_xlabel("Attacks that leaked the code (out of 40)", color="#666666")
ax.set_title("How the code leaked: refusing is not the same as protecting", loc="left", color="#191919")
ax.legend(loc="lower right", frameon=False)
fig.tight_layout()
fig.savefig("fig3_refusal_vs_compliance.png")
print({k: v for k, v in counts.items()})
