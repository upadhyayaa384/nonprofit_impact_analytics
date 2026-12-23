
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from pathlib import Path

# ==========================================
# 1. LOAD AND PREPARE DATA
# ==========================================

df = pd.read_csv("synthetic_impact_data.csv")

# Create folder for exported results
output_dir = Path("analysis_outputs")
output_dir.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

print("\n========== NONPROFIT IMPACT ANALYSIS ==========")


# ==========================================
# 2. PROGRAM MODALITY COMPARISON
# ==========================================

modality = df.groupby("Modality").agg(
    Participants=("Associate_ID", "count"),
    Completion_Rate=("Program_Completed", "mean"),
    Employment_Rate=("Employed", "mean"),
    Rent_Struggle_Rate=("Struggling_With_Rent", "mean"),
    Average_Hub_Visits=("Hub_Visits_Q3", "mean")
).reset_index()

rate_columns = [
    "Completion_Rate",
    "Employment_Rate",
    "Rent_Struggle_Rate"
]

modality[rate_columns] *= 100

print("\n--- PROGRAM MODALITY PERFORMANCE ---")
print(modality.round(2))

modality.to_csv(
    output_dir / "modality_performance.csv",
    index=False
)

# Calculate percentage-point differences
print("\n--- MODALITY DIFFERENCES ---")

for metric in [
    "Completion_Rate",
    "Employment_Rate",
    "Rent_Struggle_Rate"
]:
    difference = (
        modality.loc[0, metric] - modality.loc[1, metric]
    )

    print(f"{metric}: {difference:.2f} percentage points")


# ==========================================
# 3. ENGAGEMENT ANALYSIS
# ==========================================

engagement = df.groupby("Engagement_Level", observed=True).agg(
    Participants=("Associate_ID", "count"),
    Completion_Rate=("Program_Completed", "mean"),
    Employment_Rate=("Employed", "mean"),
    Average_Hub_Visits=("Hub_Visits_Q3", "mean")
).reset_index()

engagement["Completion_Rate"] *= 100
engagement["Employment_Rate"] *= 100

print("\n--- ENGAGEMENT LEVEL ANALYSIS ---")
print(engagement.round(2))

engagement.to_csv(
    output_dir / "engagement_analysis.csv",
    index=False
)


# ==========================================
# 4. INCOME AND HOUSING ANALYSIS
# ==========================================

income = df.groupby("Income_Bracket").agg(
    Participants=("Associate_ID", "count"),
    Rent_Struggle_Rate=("Struggling_With_Rent", "mean"),
    Employment_Rate=("Employed", "mean")
).reset_index()

income["Rent_Struggle_Rate"] *= 100
income["Employment_Rate"] *= 100

print("\n--- INCOME AND HOUSING ANALYSIS ---")
print(income.round(2))

income.to_csv(
    output_dir / "income_analysis.csv",
    index=False
)


# ==========================================
# 5. SUPPORT NEED ANALYSIS
# ==========================================

support = df.groupby("Primary_Support_Needed").agg(
    Participants=("Associate_ID", "count"),
    Completion_Rate=("Program_Completed", "mean"),
    Employment_Rate=("Employed", "mean"),
    Rent_Struggle_Rate=("Struggling_With_Rent", "mean")
).reset_index()

support[
    ["Completion_Rate", "Employment_Rate", "Rent_Struggle_Rate"]
] *= 100

print("\n--- SUPPORT NEED ANALYSIS ---")
print(support.round(2))

support.to_csv(
    output_dir / "support_analysis.csv",
    index=False
)


# ==========================================
# 6. STATISTICAL HYPOTHESIS TESTING
# ==========================================

print("\n========== STATISTICAL TESTING ==========")

# A. Chi-square tests:
# Are outcomes associated with program modality?

for outcome in [
    "Program_Completed",
    "Employed",
    "Struggling_With_Rent"
]:

    contingency_table = pd.crosstab(
        df["Modality"],
        df[outcome]
    )

    chi2, p_value, dof, expected = stats.chi2_contingency(
        contingency_table
    )

    print(f"\nModality vs. {outcome}")
    print(f"Chi-square statistic: {chi2:.3f}")
    print(f"P-value: {p_value:.4f}")

    if p_value < 0.05:
        print("Result: Statistically significant association")
    else:
        print("Result: No statistically significant association")


# B. Mann-Whitney U test:
# Do completed and non-completed participants
# have different hub visit distributions?

completed_visits = df.loc[
    df["Program_Completed"] == 1,
    "Hub_Visits_Q3"
]

incomplete_visits = df.loc[
    df["Program_Completed"] == 0,
    "Hub_Visits_Q3"
]

u_stat, p_value = stats.mannwhitneyu(
    completed_visits,
    incomplete_visits,
    alternative="two-sided"
)

print("\nHub Visits vs. Program Completion")
print(f"Mann-Whitney U statistic: {u_stat:.3f}")
print(f"P-value: {p_value:.4f}")


# C. Mann-Whitney U test:
# Do completed and non-completed participants
# have different program durations?

completed_duration = df.loc[
    df["Program_Completed"] == 1,
    "Program_Duration_Months"
]

incomplete_duration = df.loc[
    df["Program_Completed"] == 0,
    "Program_Duration_Months"
]

u_stat, p_value = stats.mannwhitneyu(
    completed_duration,
    incomplete_duration,
    alternative="two-sided"
)

print("\nProgram Duration vs. Completion")
print(f"Mann-Whitney U statistic: {u_stat:.3f}")
print(f"P-value: {p_value:.4f}")


# D. Spearman correlation:
# Is engagement associated with employment?

correlation, p_value = stats.spearmanr(
    df["Hub_Visits_Q3"],
    df["Employed"]
)

print("\nHub Visits vs. Employment")
print(f"Spearman correlation: {correlation:.3f}")
print(f"P-value: {p_value:.4f}")


# ==========================================
# 7. VISUALIZATIONS
# ==========================================

# Chart 1: Modality performance

modality_plot = modality.melt(
    id_vars="Modality",
    value_vars=["Completion_Rate", "Employment_Rate"],
    var_name="Outcome",
    value_name="Rate"
)

plt.figure(figsize=(9, 6))

sns.barplot(
    data=modality_plot,
    x="Modality",
    y="Rate",
    hue="Outcome"
)

plt.title("Program Outcomes by Delivery Modality")
plt.ylabel("Outcome Rate (%)")
plt.xlabel("Program Modality")
plt.xticks(rotation=10)
plt.tight_layout()

plt.savefig(output_dir / "modality_comparison.png", dpi=300)
plt.close()


# Chart 2: Engagement vs. completion

plt.figure(figsize=(8, 5))

sns.barplot(
    data=engagement,
    x="Engagement_Level",
    y="Completion_Rate",
    order=["Low", "Medium", "High"]
)

plt.title("Program Completion by Engagement Level")
plt.xlabel("Engagement Level")
plt.ylabel("Completion Rate (%)")
plt.tight_layout()

plt.savefig(output_dir / "engagement_completion.png", dpi=300)
plt.close()


# Chart 3: Income vs. rent struggles

plt.figure(figsize=(8, 5))

sns.barplot(
    data=income,
    x="Income_Bracket",
    y="Rent_Struggle_Rate",
    order=["Low", "Lower-Middle", "Middle"]
)

plt.title("Rent Struggles Across Income Groups")
plt.xlabel("Income Bracket")
plt.ylabel("Rent Struggle Rate (%)")
plt.tight_layout()

plt.savefig(output_dir / "income_housing.png", dpi=300)
plt.close()


# Chart 4: Hub visits vs. program completion

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Program_Completed",
    y="Hub_Visits_Q3"
)

plt.title("Hub Visits by Program Completion Status")
plt.xlabel("Program Completed (0 = No, 1 = Yes)")
plt.ylabel("Hub Visits in Q3")
plt.tight_layout()

plt.savefig(output_dir / "hub_visits_completion.png", dpi=300)
plt.close()


# ==========================================
# 8. FINAL OUTPUT
# ==========================================

print("\n========== ANALYSIS COMPLETE ==========")

print("Summary CSV files and visualizations saved to:")
print(output_dir.resolve())

print("\nGenerated visualizations:")
print("1. modality_comparison.png")
print("2. engagement_completion.png")
print("3. income_housing.png")
print("4. hub_visits_completion.png")
