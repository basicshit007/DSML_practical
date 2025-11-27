import pandas as pd

# Load Dataset
df = pd.read_csv("./House Data.csv")

# 1. Display first few records
print("----- HEAD OF DATASET -----")
print(df.head())

# 2. Count unique values in each column
print("\n----- UNIQUE VALUES PER COLUMN -----")
print(df.nunique())

# 3. Display format / datatype of each column
print("\n----- COLUMN DATA TYPES -----")
print(df.dtypes)

# 4. Convert variable data types
# Example conversions — change as per your dataset

# Convert price to float
if 'Price' in df.columns:
    df['Price'] = df['Price'].astype(float)

# Convert Bedroom count to integer
if 'Bedrooms' in df.columns:
    df['Bedrooms'] = df['Bedrooms'].astype('int64')

# Convert Date column to datetime
for col in df.columns:
    if 'date' in col.lower():
        df[col] = pd.to_datetime(df[col], errors='coerce')

print("\n----- DATA TYPES AFTER CONVERSION -----")
print(df.dtypes)

# 5. Identify missing values
print("\n----- MISSING VALUES COUNT -----")
print(df.isnull().sum())

# 6. Fill missing values
# Numerical columns → fill with mean
num_cols = df.select_dtypes(include=['int64', 'float64']).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].mean())

# Categorical columns → fill with mode
cat_cols = df.select_dtypes(include=['object']).columns
df[cat_cols] = df[cat_cols].fillna(df[cat_cols].mode().iloc[0])

print("\n----- MISSING VALUES AFTER FILLING -----")
print(df.isnull().sum())

# 7. Save cleaned dataset
df.to_csv("House_Data_Cleaned.csv", index=False)
print("\nCleaned dataset saved as: House_Data_Cleaned.csv")
