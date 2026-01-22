import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import mannwhitneyu, chi2_contingency

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(THIS_DIR)

DATA = os.path.join(PROJECT_ROOT, "data", "processed", "cleveland_heart_clean.csv")
FIG_DIR = os.path.join(PROJECT_ROOT, "outputs", "figures")
TAB_DIR = os.path.join(PROJECT_ROOT, "outputs", "summary_tables")

os.makedirs(FIG_DIR, exist_ok = True)
os.makedirs(TAB_DIR, exist_ok = True)

sns.set_theme(context = "paper", style = "whitegrid")

df=pd.read_csv(DATA)
print("Loaded:", df.shape)

cont_vars = ["age", "trestbps", "chol","thalach","oldpeak"]

desc_rows = []

for g, sub in df.groupby("has_disease"):
    row = {"has_disease": g, "n": len(sub)}
    for c in cont_vars:
        row[f"{c}_median"] = sub[c].median()
        row[f"{c}_iqr"] = sub[c].quantile(0.75) - sub[c].quantile(0.25)
    desc_rows.append(row)

desc_df = pd.DataFrame(desc_rows)

desc_df.to_csv(os.path.join(TAB_DIR, "descriptives_by_group.csv"), index = False)

tests = []

g0 = df[df["has_disease"]==0]
g1 = df[df["has_disease"]==1]

for c in cont_vars:
    x = g0[c].dropna()
    y = g1[c].dropna()

    stat, p = mannwhitneyu(x, y, alternative = "two-sided")

    tests.append({
        "feature":c,
        "test": "Mann-Whitney U",
        "statistic": stat,
        "p_value": p,
    })

tests_df = pd.DataFrame(tests).sort_values("p_value")
tests_df.to_csv(os.path.join(TAB_DIR, "hypothesis_tests.csv"), index = False)

def rank_biserial(x,y):
    u, _ = mannwhitneyu(x, y, alternative = "two-sided")
    n1 = len(x)
    n2 = len(y)
    return 1 - (2*u)/(n1*n2)

effects = []

for c in cont_vars:
    r = rank_biserial(
        g0[c].dropna(),
        g1[c].dropna()
    )
    effects.append({
        "feature": c,
        "effect_size": r
    })

effects_df = pd.DataFrame(effects)
effects_df.to_csv(os.path.join(TAB_DIR, "effects_sizes.csv"), index = False)

plt.figure(figsize = (7,4))
sns.violinplot(
    data = df,
    x = "has_disease",
    y = "age",
    inner = "quartile",
    cut = 0
)

plt.title("Age Distribution by Heart Disease Status")
plt.xlabel("Heart Disease (0 = No, 1 = Yes)")
plt.ylabel("Age (years)")

plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, "age_violin.png"), dpi = 300)
plt.close()