
import pandas as pd
import numpy as np
import statsmodels.formula.api as smf
import os

# Load dataset
df = pd.read_csv("synthetic_impact_data.csv")

# Prepare outcome variable
df["Program_Completed"] = df["Program_Completed"].astype(int)

# Build logistic regression model
formula = """
Program_Completed ~ C(Modality, Treatment(reference="Virtual Launchpad"))
+ Age
+ Program_Duration_Months
+ Hub_Visits_Q3
"""

model = smf.logit(formula=formula, data=df).fit()

# Display model results
print("\n========== LOGISTIC REGRESSION RESULTS ==========")
print(model.summary())

# Calculate odds ratios and confidence intervals
odds_ratios = pd.DataFrame({
    "Odds_Ratio": np.exp(model.params),
    "CI_Lower": np.exp(model.conf_int()[0]),
    "CI_Upper": np.exp(model.conf_int()[1]),
    "P_Value": model.pvalues
})

print("\n========== ODDS RATIOS ==========")
print(odds_ratios.round(4))

# Save results
os.makedirs("analysis_outputs", exist_ok=True)

with open("analysis_outputs/logistic_regression_summary.txt", "w") as file:
    file.write(str(model.summary()))
    file.write("\n\nODDS RATIOS\n")
    file.write(odds_ratios.round(4).to_string())

print("\nLogistic regression analysis completed!")
print("Results saved to analysis_outputs/logistic_regression_summary.txt")
