import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import mannwhitneyu

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(THIS_DIR)

DATA = os.path.join(PROJECT_ROOT, "data", "processed", "cleveland_heart_clean.csv")

FIG_DIR = os.path.join(PROJECT_ROOT, "reports", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

df = pd.read_csv(DATA)

sns.set_theme(
    style = "white",
    context = "paper",
    font_scale = 1.2
)

plt.rcParams.update({
    "figure.dpi": 300,
    "savefig.dpi":300,
    "axes.linewidth": 1.2,
    "axes.labelsize": 12,
    "axes.titlesize": 13,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
})

def add_pvalue(ax, x1, x2, y, p):
    if p<0.001:
        label = "***"
    elif p<0.01:
        label = "**"
    elif p<0.05:
        label = "*"
    else:
        label = "ns"

    ax.plot([x1,x1,x2,x2], [y-0.5, y,y, y-0.5], lw=1.2, c="black")
    ax.text((x1+x2)/2, y + 0.3, label, horizontalalignment="center", verticalalignment="bottom")

continuous_var = ["age", "trestbps", "chol", "thalach", "oldpeak"]

for var in continuous_var:

    group0 = df[df["has_disease"] == 0][var]
    group1 = df[df["has_disease"] == 1][var]

    stat, p = mannwhitneyu(group0, group1)
    plt.figure(figsize=(4.5,4))

    ax = sns.violinplot(
        x = "has_disease",
        y = var,
        data = df,
        inner = None,
        color = "lightgray"
    )

    sns.boxplot(
        x = "has_disease",
        y = var,
        data = df,
        width=0.25,
        showcaps=True,
        boxprops = {"facecolor": "white", "zorder": 3},
        showfliers=False,
        whiskerprops = {"linewidth": 1.2},
        ax = ax
    )

    ax.set_xticks([0,1])
    ax.set_xticklabels(["No disease", "Disease"])
    ax.set_xlabel("")
    ax.set_ylabel(var)
    ax.set_title(f"{var} distribution by heart disease status")

    y_max = df[var].max()
    add_pvalue(ax, 0, 1, y_max + 2, p)

    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, f"{var}_by_disease.png"))
    plt.close()

