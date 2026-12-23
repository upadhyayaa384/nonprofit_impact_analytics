
import pandas as pd

# Load dataset
df = pd.read_csv("synthetic_impact_data.csv")

print("\n========== DATASET OVERVIEW ==========")

# Basic dataset information
print("\nDataset dimensions:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

# Data types and missing values
print("\n========== DATA QUALITY ==========")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

# Check unique values in categorical columns
print("\n========== CATEGORY DISTRIBUTIONS ==========")

categorical_columns = [
    "Modality",
    "Housing_Status",
    "Primary_Support_Needed"
]

for col in categorical_columns:
    print(f"\n{col}:")
    print(df[col].value_counts())

# Numerical summary
print("\n========== NUMERICAL SUMMARY ==========")
print(df.describe())

# Outcome distributions
print("\n========== OUTCOME DISTRIBUTIONS ==========")

outcomes = [
    "Program_Completed",
    "Employed",
    "Struggling_With_Rent"
]

for col in outcomes:
    print(f"\n{col}:")
    print(df[col].value_counts(normalize=True) * 100)
