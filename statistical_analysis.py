
import pandas as pd
import numpy as np

from scipy import stats
from statsmodels.stats.proportion import (
    proportion_confint,
    confint_proportions_2indep
)
from statsmodels.stats.multitest import multipletests

# ==========================================
# 1. LOAD DATA
# ==========================================

df = pd.read_csv("synthetic_impact_data.csv")

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 150)

print("\n========== ADVANCED STATISTICAL ANALYSIS ==========")


# ==========================================
# 2. CONFIDENCE INTERVALS FOR OUTCOME RATES
# ==========================================

print("\n--- 95% CONFIDENCE INTERVALS ---")

outcomes = [
    "Program_Completed",
    "Employed",
    "Struggling_With_Rent"
]

for outcome in outcomes:

    successes = df[outcome].sum()
    total = len(df)

    rate = successes / total

    lower, upper = proportion_confint(
        successes,
        total,
        method="wilson"
    )

    print(f"\n{outcome}")
    print(f"Rate: {rate * 100:.2f}%")
    print(f"95% CI: {lower * 100:.2f}% - {upper * 100:.2f}%")


# ==========================================
# 3. CONFIDENCE INTERVALS BY MODALITY
# ==========================================

print("\n--- MODALITY CONFIDENCE INTERVALS ---")

for modality in df["Modality"].unique():

    group = df[df["Modality"] == modality]

    print(f"\n{modality}")

    for outcome in ["Program_Completed", "Employed"]:

        successes = group[outcome].sum()
        total = len(group)

        lower, upper = proportion_confint(
            successes,
            total,
            method="wilson"
        )

        print(
            f"{outcome}: "
            f"{successes / total * 100:.2f}% "
            f"({lower * 100:.2f}% - {upper * 100:.2f}%)"
        )


# ==========================================
# 4. EFFECT SIZES: CRAMER'S V
# ==========================================

print("\n--- EFFECT SIZE ANALYSIS ---")

for outcome in outcomes:

    table = pd.crosstab(df["Modality"], df[outcome])

    chi2, p, dof, expected = stats.chi2_contingency(table)

    n = table.to_numpy().sum()

    min_dimension = min(table.shape) - 1

    cramers_v = np.sqrt(
        chi2 / (n * min_dimension)
    )

    print(f"\n{outcome}")
    print(f"Chi-square: {chi2:.3f}")
    print(f"Cramer's V: {cramers_v:.3f}")


# ==========================================
# 5. DIFFERENCE IN COMPLETION AND EMPLOYMENT
# ==========================================

print("\n--- MODALITY DIFFERENCE WITH CONFIDENCE INTERVALS ---")

for outcome in ["Program_Completed", "Employed"]:

    table = pd.crosstab(
        df["Engagement_Level"],
        df[outcome]
    )

    chi2, p_value, dof, expected = stats.chi2_contingency(
        table
    )

    n = table.to_numpy().sum()

    cramers_v = np.sqrt(
        chi2 / (n * min(table.shape) - n)
    )

    print(f"\nEngagement vs. {outcome}")
    print(f"Chi-square: {chi2:.3f}")
    print(f"P-value: {p_value:.4f}")
    print(f"Cramer's V: {cramers_v:.3f}")


# ==========================================
# 6. MULTIPLE HYPOTHESIS TESTING
# ==========================================

print("\n--- MULTIPLE TESTING CORRECTION ---")

test_results = []

# A. Modality vs. participant outcomes
for outcome in [
    "Program_Completed",
    "Employed",
    "Struggling_With_Rent"
]:

    table = pd.crosstab(df["Modality"], df[outcome])

    chi2, p, dof, expected = stats.chi2_contingency(table)

    test_results.append({
        "Test": f"Modality vs {outcome}",
        "Raw_P_Value": p
    })


# B. Engagement vs. participant outcomes
for outcome in ["Program_Completed", "Employed"]:

    table = pd.crosstab(df["Engagement_Level"], df[outcome])

    chi2, p, dof, expected = stats.chi2_contingency(table)

    test_results.append({
        "Test": f"Engagement vs {outcome}",
        "Raw_P_Value": p
    })


# C. Program duration vs. completion
completed = df[df["Program_Completed"] == 1][
    "Program_Duration_Months"
]

not_completed = df[df["Program_Completed"] == 0][
    "Program_Duration_Months"
]

u_stat, p = stats.mannwhitneyu(
    completed,
    not_completed,
    alternative="two-sided"
)

test_results.append({
    "Test": "Duration vs Completion",
    "Raw_P_Value": p
})


# D. Hub visits vs. employment
correlation, p = stats.spearmanr(
    df["Hub_Visits_Q3"],
    df["Employed"]
)

test_results.append({
    "Test": "Hub Visits vs Employment",
    "Raw_P_Value": p
})


# E. Apply Holm correction to all seven tests
results = pd.DataFrame(test_results)

results["Adjusted_P_Value"] = multipletests(
    results["Raw_P_Value"],
    method="holm"
)[1]

results["Significant"] = (
    results["Adjusted_P_Value"] < 0.05
)

print(results.to_string(index=False))

results.to_csv(
    "analysis_outputs/statistical_test_results.csv",
    index=False
)


# ==========================================
# 7. EXPORT RESULTS
# ==========================================

print("\n========== ANALYSIS COMPLETE ==========")

print("Statistical results saved to:")
print("analysis_outputs/statistical_test_results.csv")
