import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./House Data.csv')
print(df.head())

df=df.select_dtypes(include=['number'])

print("Standard Deviation:\n", df.std())
print("\nVariance:\n", df.var())

print("\n25th Percentile:\n", df.quantile(0.25))
print("\n50th Percentile (Median):\n", df.quantile(0.50))
print("\n75th Percentile:\n", df.quantile(0.75))

for col in df.columns:
    plt.figure(figsize=(6,4))
    plt.hist(df[col].dropna())
    plt.title(f'Histogram of {col}')
    plt.xlabel(col)
    plt.ylabel('Frequency')
    plt.show()