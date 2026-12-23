# Nonprofit Impact & Cohort Analytics

An end-to-end data analytics project exploring workforce outcomes, program completion, participant engagement, and housing stability across nonprofit program delivery models.

## Interactive Dashboard

[**Live Tableau Public Dashboard**](https://public.tableau.com/views/NonprofitImpactCohortAnalytics/ImpactOverview?:language=en-US&publish=yes)
![Nonprofit Impact & Cohort Analytics Dashboard](dashboard_preview.png)

The dashboard includes interactive KPI cards, cohort comparisons, and a delivery-modality filter to explore participant outcomes.

## Project Overview

This project uses a synthetic dataset of 500 participant profiles to demonstrate how data analytics can support nonprofit program evaluation and stakeholder reporting.

The analysis compares virtual and in-person program delivery, explores relationships between participant engagement and outcomes, and examines differences in employment and housing stability.

## Key Features

- **Synthetic Data Generation:** Created 500 participant records using Python, Pandas, NumPy, and Faker.
- **Data Quality Checks:** Evaluated missing values, duplicate records, and dataset consistency.
- **Cohort Analysis:** Compared program completion, employment, and housing instability across delivery modalities and engagement levels.
- **Statistical Analysis:** Applied chi-square tests, Mann–Whitney U tests, Spearman correlation, confidence intervals, and multiple-testing correction.
- **Regression Analysis:** Used logistic regression to examine factors associated with program completion.
- **Data Visualization:** Developed an interactive Tableau Public dashboard with KPI cards, comparative charts, and modality filters.

## Selected Findings

- In-person participants had a program completion rate of **74.3%**, compared with **59.3%** for virtual participants.
- Employment rates were **65.5%** for in-person participants and **54.4%** for virtual participants.
- Higher engagement levels were associated with higher program completion rates.
- The adjusted logistic regression model did not find a statistically significant difference in completion odds between delivery modalities.

## Tools & Technologies

- Python
- Pandas, NumPy
- SciPy, Statsmodels
- Matplotlib, Seaborn
- Tableau Public
- Git & GitHub

## Project Structure

- `generate_data.py` – Generates the synthetic participant dataset.
- `data_quality_check.py` – Checks dataset quality and consistency.
- `impact_analysis.py` – Performs exploratory and cohort analysis.
- `statistical_analysis.py` – Runs statistical tests and regression analysis.
- `synthetic_impact_data.csv` – Synthetic dataset used throughout the project.
- `analysis_outputs/` – Contains generated analytical visualizations.

## How to Run

Install the required libraries:

```bash
pip install pandas numpy faker scipy statsmodels matplotlib seaborn
```

Generate the dataset:

```bash
python generate_data.py
```

Run the data quality checks:

```bash
python data_quality_check.py
```

Run the analysis:

```bash
python impact_analysis.py
python statistical_analysis.py
```

## Data Note

This project uses entirely synthetic data created for analytical demonstration. Findings are illustrative and do not represent actual nonprofit participants, program outcomes, or causal relationships.
