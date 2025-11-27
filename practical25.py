import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, MinMaxScaler

# -------------------------------
# 1. Load Dataset
# -------------------------------
df = pd.read_csv("./House Data.csv")   # change name as per your file
print("Original Data:")
print(df.head())
print("\n")

# -------------------------------
# 2. Check Basic Info
# -------------------------------
print("Dataset Info:")
print(df.info())
print("\n")

print("Missing Values:")
print(df.isnull().sum())
print("\n")

# -------------------------------
# 3. Remove Duplicate Rows
# -------------------------------
df = df.drop_duplicates()
print("Duplicates removed.\n")

# -------------------------------
# 4. Handle Missing Values
# -------------------------------

# For numeric columns → fill mean
numeric_cols = df.select_dtypes(include=['int64','float64']).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# For categorical columns → fill mode
categorical_cols = df.select_dtypes(include=['object']).columns
df[categorical_cols] = df[categorical_cols].fillna(df[categorical_cols].mode().iloc[0])

print("Missing values handled.\n")

# -------------------------------
# 5. Handle Outliers (IQR Method)
# -------------------------------
for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    # clip outliers
    df[col] = np.clip(df[col], lower, upper)

print("Outliers handled.\n")

# -------------------------------
# 6. Encode Categorical Columns
# -------------------------------
le = LabelEncoder()

for col in categorical_cols:
    df[col] = le.fit_transform(df[col])

print("Categorical columns encoded.\n")

# -------------------------------
# 7. Feature Scaling (Normalization)
# -------------------------------
scaler = MinMaxScaler()
df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

print("Numeric columns scaled using MinMaxScaler.\n")

# -------------------------------
# 8. Final Cleaned Dataset
# -------------------------------
print("Final Cleaned Dataset:")
print(df.head())

# Optional: save cleaned data
df.to_csv("House_Price_Cleaned.csv", index=False)
print("\nCleaned dataset saved as House_Price_Cleaned.csv")
