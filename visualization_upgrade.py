
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

from statsmodels.stats.proportion import proportion_confint

# ==========================================
# 1. LOAD DATA
# ==========================================

df = pd.read_csv("synthetic_impact_data.csv")

os.makedirs("analysis_outputs", exist_ok=True)

# ==========================================
# 2. CALCULATE MODALITY METRICS
# ==========================================

modalities = [
    "In-Person Launchpad",
    "Virtual Launchpad"
]

outcomes = [
    "Program_Completed",
    "Employed"
]

metrics = {}

for outcome in outcomes:

    rates = []
    lower_errors = []
    upper_errors = []

    for modality in modalities:

        group = df[df["Modality"] == modality]

        successes = group[outcome].sum()
        total = len(group)

        rate = successes / total

        lower, upper = proportion_confint(
            successes,
            total,
            method="wilson"
        )

        rates.append(rate * 100)
        lower_errors.append((rate - lower) * 100)
        upper_errors.append((upper - rate) * 100)

    metrics[outcome] = {
        "rates": rates,
        "lower": lower_errors,
        "upper": upper_errors
    }


# ==========================================
# 3. CREATE VISUALIZATION
# ==========================================

x = np.arange(len(modalities))
width = 0.32

fig, ax = plt.subplots(figsize=(11, 7))

colors = ["#526F9E", "#D08A67"]

for i, outcome in enumerate(outcomes):

    offset = (i - 0.5) * width

    values = metrics[outcome]["rates"]

    errors = np.array([
        metrics[outcome]["lower"],
        metrics[outcome]["upper"]
    ])

    bars = ax.bar(
        x + offset,
        values,
        width,
        label=outcome.replace("_", " "),
        color=colors[i],
        yerr=errors,
        capsize=5,
        error_kw={"elinewidth": 1.5}
    )

    # Percentage labels
    for bar, value in zip(bars, values):

        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 3,
            f"{value:.1f}%",
            ha="center",
            fontsize=10,
            fontweight="bold"
        )


# ==========================================
# 4. FORMAT CHART
# ==========================================

ax.set_title(
    "Program Outcomes by Delivery Modality",
    fontsize=16,
    fontweight="bold",
    pad=20
)

ax.set_ylabel("Outcome Rate (%)", fontsize=12)

ax.set_xlabel("Program Modality", fontsize=12)

ax.set_xticks(x)

ax.set_xticklabels(modalities)

ax.set_ylim(0, 100)

ax.legend(
    title="Outcome",
    frameon=False
)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.3
)

ax.set_axisbelow(True)

plt.tight_layout()

# ==========================================
# 5. EXPORT
# ==========================================

plt.savefig(
    "analysis_outputs/modality_comparison_advanced.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Advanced modality visualization generated!")
