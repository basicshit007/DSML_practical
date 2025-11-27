import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('./IRIS.csv')

print(df.head())

# Only select numeric columns
numeric_cols = df.select_dtypes(include='number').columns

# ------------------------------
# 1. Boxplot for each feature
# ------------------------------
for col in numeric_cols:
    plt.figure(figsize=(6,4))
    plt.boxplot(df[col])
    plt.title(f'Boxplot of {col}')
    plt.xlabel(col)
    plt.ylabel('Values')
    plt.show()

print("\n\n--- Outlier Detection Using IQR Method ---")

# ------------------------------
# 2. Outlier Detection
# ------------------------------
for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)][col]

    print(f"\nFeature: {col}")
    print(f"Lower Bound = {lower:.2f}")
    print(f"Upper Bound = {upper:.2f}")
    print(f"Outliers Count = {len(outliers)}")
    print(outliers.values if len(outliers) > 0 else "No Outliers Found")
