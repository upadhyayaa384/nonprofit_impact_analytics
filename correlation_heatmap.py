
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("synthetic_impact_data.csv")

# Select variables for correlation analysis
columns = [
    "Age",
    "Program_Duration_Months",
    "Hub_Visits_Q3",
    "Program_Completed",
    "Employed",
    "Struggling_With_Rent"
]

correlation_matrix = df[columns].corr()

# Create output folder
os.makedirs("analysis_outputs", exist_ok=True)

# Generate heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="RdBu_r",
    center=0,
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)

plt.title("Correlation Between Participant Characteristics and Outcomes",
          fontsize=14, fontweight="bold", pad=15)

plt.tight_layout()

plt.savefig(
    "analysis_outputs/correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Correlation heatmap generated!")
print(correlation_matrix.round(3))
