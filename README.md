# Clinical Statistical Analysis of Heart Disease Risk Factors

## Overview

Cardiovascular disease remains a leading cause of mortality worldwide.
This project performs a clinical statistical analysis of the UCI Cleveland Heart Disease dataset to identify variables that demonstrate meaningful separation between patients with and without diagnosed heart disease.

Rather than focusing on predictive modeling, this analysis emphasizes statistical rigor, effect size interpretation, and clinical relevance, mirroring early stage exploratory analysis performed in healthcare and life sciences settings.

---

## Dataset

**Source**
UCI Machine Learning Repository - Cleveland Heart Disease Dataset

**Samples:** 303 patients

**Outcome variable:**
- 'num = 0' - no heart disease
- 'num = 1' - presence of heart disease

A binary target variable ('has disease') was derived for analysis.

---

## Methods

### Data Processing
- Conversion of missing values ('? - NaN')
- Numeric type enforcement
- Creation of binary disease outcome
- Removal of rows with missing key continuous variables

### Statistical Approach
- Distribution assessment using Shapiro-Wilk test
- Non-parametric group comparison using Mann-Whitney U test
- Reporting of median and interquartile range (IQR)
- Visualisation using violin + boxplot overlay
- Statistical annotation of significance

This approach was chosen due to non-normal distribution commonly observed in clinical datasets.

---

## Variables Analysed 

Continuous clinical variables:

- Age
- Resting blood pressure ('trestbps')
- Serum cholesterol ('chol')
- Maximum heart rate achieved ('thalach')
- ST depression induced by exercise ('oldpeak')

---

## Key Findings

### Strong Associations
- **ST depression ('oldpeak')** showed the strongest separation between disease and non-disease groups, consistent with ischemic ECG changes.
- **Maximum heart rate ('thalach')** was significantly lower in patients with heart disease, reflecting reduced exercise tolerance.
- **Age** demonstrated a moderate but clinically meaningful association.

### Weak or Limited Associations
- **Total Cholesterol ('chol')** showed substantial overlap between groups, consistent with known limitations of total cholesterol as a standalone diagnostic marker.
- **Resting blood pressure ('trestbps')** demonstrated minimal discriminative power in isolation.

---

## Clinical Interpretation

The analysis highlights that physiological stress-response variables (exercise-induced ECG changes and heart rate response) provide substantially greater diagnostic signal than demographic or single laboratory measurements alone.

These findings align with modern clinical understanding and underscore the importance of multivariate modeling in cardiovascular risk assessment.

---

## Outputs

- Quality statistical figures
- Summary tables reporting median and IQR values
- Fully reproducible data analysis pipeline

---

## Tools Used

- Python
- Pandas
- Scipy
- Seaborn
- Matplotlib
