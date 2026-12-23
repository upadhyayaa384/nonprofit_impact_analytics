
import pandas as pd
import numpy as np

# Reproducibility
np.random.seed(42)

# Generate 500 synthetic associates
n = 500

# 1. Participant characteristics
df = pd.DataFrame({
    "Associate_ID": [f"A{i:04d}" for i in range(1, n + 1)],

    "Age": np.random.randint(18, 55, n),

    "Modality": np.random.choice(
        ["In-Person Launchpad", "Virtual Launchpad"],
        n,
        p=[0.57, 0.43]
    ),

    "Enrollment_Cohort": np.random.choice(
        ["2025-Q1", "2025-Q2", "2025-Q3",
         "2025-Q4", "2026-Q1"],
        n
    ),

    "Program_Duration_Months": np.random.randint(1, 13, n),

    "Income_Bracket": np.random.choice(
        ["Low", "Lower-Middle", "Middle"],
        n,
        p=[0.55, 0.30, 0.15]
    ),

    "Primary_Support_Needed": np.random.choice(
        ["Housing Assistance", "Career Counseling",
         "Mental Health", "Financial Literacy"],
        n
    )
})

# 2. Housing characteristics
df["Housing_Status"] = np.random.choice(
    ["Stably Housed", "Unstably Housed",
     "With Family", "Correctional/Treatment"],
    n,
    p=[0.58, 0.24, 0.15, 0.03]
)

# 3. Engagement
df["Hub_Visits_Q3"] = np.random.poisson(
    np.where(
        df["Modality"] == "In-Person Launchpad",
        8, 4
    )
)

df["Hub_Visits_Q3"] = df["Hub_Visits_Q3"].clip(0, 20)

df["Engagement_Level"] = pd.cut(
    df["Hub_Visits_Q3"],
    bins=[-1, 3, 7, 20],
    labels=["Low", "Medium", "High"]
)

# 4. Program completion
completion_probability = (
    0.45
    + 0.12 * (df["Engagement_Level"] == "Medium")
    + 0.23 * (df["Engagement_Level"] == "High")
    + 0.08 * (df["Program_Duration_Months"] >= 6)
    + 0.05 * (df["Modality"] == "In-Person Launchpad")
)

completion_probability = completion_probability.clip(0, 0.95)

df["Program_Completed"] = np.random.binomial(
    1, completion_probability
)

# 5. Employment
employment_probability = (
    0.35
    + 0.25 * df["Program_Completed"]
    + 0.10 * (df["Engagement_Level"] == "High")
    + 0.08 * (df["Income_Bracket"] != "Low")
)

employment_probability = employment_probability.clip(0, 0.95)

df["Employed"] = np.random.binomial(
    1, employment_probability
)

# 6. Housing stability and rent struggles
housing_risk = (
    0.12
    + 0.25 * (df["Income_Bracket"] == "Low")
    + 0.15 * (df["Housing_Status"] == "Unstably Housed")
    - 0.12 * df["Employed"]
)

housing_risk = housing_risk.clip(0.02, 0.90)

df["Struggling_With_Rent"] = np.random.binomial(
    1, housing_risk
)

# 7. Export dataset
df.to_csv("synthetic_impact_data.csv", index=False)

print("Synthetic dataset generated successfully!")
print("Dataset dimensions:", df.shape)
print("\nPreview:")
print(df.head())
