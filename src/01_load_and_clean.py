import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import shapiro

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

PROJECT_ROOT = os.path.dirname(THIS_DIR)

print("PROJECT ROOT:", PROJECT_ROOT)

DATA_RAW = os.path.join(PROJECT_ROOT, "data", "raw", "processed.cleveland.data")
DATA_PROCESSED = os.path.join(PROJECT_ROOT, "data", "processed", "cleveland_heart_clean.csv")
FIG_DIR = os.path.join(PROJECT_ROOT, "outputs", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# Labeling column names in the dataset
COLS = [
    "age",
    "sex",
    "cp", # chest pain type (1-4)
    "trestbps", # resting blood pressure
    "chol", # serum cholesterol
    "fbs", # fasting blood sugar > 120 mg/dl
    "restecg", # resting ECG results
    "thalach", # max heart rate achieved
    "exang", # exercise induced angina
    "oldpeak", # ST depression induced by exercise
    "slope", # slope of peak exercise ST segment
    "ca", # number of major vessels (0-3) coloured by fluoroscopy
    "thal", # thalassemia
    "num", # diagnosis (0=no disease, 1-4=disease)
]

# loading raw dataset
print("Project Root:", PROJECT_ROOT)
print("Loading from: ", DATA_RAW)

df = pd.read_csv(
    DATA_RAW,
    header=None,
    names=COLS,
    na_values="?"  # treat ? as NaN values
)

print("\nRaw Shape: ", df.shape)
print("\nHead: ")
print(df.head())

print("\nInfo:")
print(df.info())

print("\nMissing values per columns:")
print(df.isna().sum())

# Cleaning the dataset

# Convert non-numeric values in columns to numeric
numeric_cols = COLS
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["has_disease"] = (df["num"]>0).astype(int)

print("\nValue counts for num (original target):")
print(df["num"].value_counts(dropna=False))

print("\nValue counts for has_disease (binary):")
print(df["has_disease"].value_counts(dropna=False))

# Dropping rows where key continous variables are missing
count_vars = ["age", "trestbps", "chol", "thalach", "oldpeak", "ca", "thal"]
df_basic = df.dropna(subset=count_vars)

print("\nShape after dropping rows with missing in main continous vars:", df_basic.shape)

# Distribution + Normality Check

sns.set_theme(style="whitegrid")

for c in count_vars:
    plt.figure(figsize=[7, 4])
    sns.histplot(df_basic[c], kde=True)
    plt.title(f"Distribution of {c}")
    plt.xlabel(c)
    plt.ylabel("Count")
    plt.tight_layout()

    out_path = os.path.join(FIG_DIR, f"dis_{c}.png")
    plt.savefig(out_path, dpi = 300, bbox_inches="tight")
    plt.show()
    plt.close()

print("\nShapiro-Wilk normality test (on df_basic):")
for c in count_vars:
    series = df_basic[c].dropna()
    stat, p = shapiro(series)
    print(f"{c:9s} -> p = {p:.4f} (n={len(series)})")

# Saving the clean dataset
processed_dir = os.path.dirname(DATA_PROCESSED)
os.makedirs(processed_dir, exist_ok=True)

df_basic.to_csv(DATA_PROCESSED, index=False)
print("\nSaved cleaned dataset to: ", DATA_PROCESSED)