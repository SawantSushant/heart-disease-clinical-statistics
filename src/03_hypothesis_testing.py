import os
import pandas as pd
from scipy.stats import mannwhitneyu
from scipy.stats import chi2_contingency

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(THIS_DIR)

DATA = os.path.join(PROJECT_ROOT, "data", "processed", "cleveland_heart_clean.csv")

df = pd.read_csv(DATA)

# Continuous Variables
continuous_vars = ["age", "trestbps", "chol", "thalach", "oldpeak"]

results = []

for var in continuous_vars:
    group0 = df[df["has_disease"] == 0][var].dropna()
    group1 = df[df["has_disease"] == 1][var].dropna()

    stat, p = mannwhitneyu(group0, group1, alternative = "two-sided")

    results.append({
        "variable": var,
        "n_no_disease": len(group0),
        "n_disease": len(group1),
        "u_statistic": stat,
        "p_value": p
    })

mw_results = pd.DataFrame(results)
print(mw_results)

#Categorical Variables
table = pd.crosstab(df["sex"], df["has_disease"])
chi2, p, dof, expected = chi2_contingency(table)

print("Chi-square p-value:", p)
print(table)

catergorical_vars = ["sex", "cp", "fbs", "exang", "restecg", "slope", "thal"]
cat_results = []

for var in catergorical_vars:
    table = pd.crosstab(df[var], df["has_disease"])
    chi2, p, dof, exp = chi2_contingency(table)

    cat_results.append({
        "variable": var,
        "p_value": p,
        "degrees_of_freedom": dof
    })

cat_df = pd.DataFrame(cat_results)
print(cat_df)
