
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
import os

df = pd.read_csv("synthetic_impact_data.csv")

# Recreate the logistic regression model
formula = """
Program_Completed ~ C(Modality, Treatment(reference="Virtual Launchpad"))
+ Age
+ Program_Duration_Months
+ Hub_Visits_Q3
"""

model = smf.logit(formula=formula, data=df).fit()

# Calculate odds ratios and 95% confidence intervals
results = pd.DataFrame({
    "Odds_Ratio": np.exp(model.params),
    "Lower_CI": np.exp(model.conf_int()[0]),
    "Upper_CI": np.exp(model.conf_int()[1])
})

# Remove intercept (not useful for this chart)
results = results.drop("Intercept")

# Shorten variable names
results.index = [
    "In-Person vs. Virtual",
    "Age",
    "Program Duration",
    "Hub Visits"
]

# Create chart
os.makedirs("analysis_outputs", exist_ok=True)

fig, ax = plt.subplots(figsize=(10, 6))

y_positions = np.arange(len(results))

ax.errorbar(
    results["Odds_Ratio"],
    y_positions,
    xerr=[
        results["Odds_Ratio"] - results["Lower_CI"],
        results["Upper_CI"] - results["Odds_Ratio"]
    ],
    fmt="o",
    capsize=5,
    markersize=8
)

# Reference line: odds ratio of 1
ax.axvline(1, linestyle="--", color="gray", alpha=0.7)

ax.set_yticks(y_positions)
ax.set_yticklabels(results.index)
ax.invert_yaxis()

ax.set_xlabel("Odds Ratio (95% Confidence Interval)")
ax.set_title(
    "Factors Associated with Program Completion",
    fontsize=14,
    fontweight="bold"
)

ax.grid(axis="x", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "analysis_outputs/logistic_regression_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Regression visualization generated!")
print(results.round(3))
