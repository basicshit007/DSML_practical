import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('./IRIS.csv')

print(df.head())
print('\n\n')

#List down the features and their types (e.g., numeric, nominal) available in the dataset.

for col in df.columns:
    if df[col].dtype=='float64' or df[col].dtype=='int64':
        dtype='Numeric'
    else:
        dtype='Nominal'
        
    print(f'Feature: {col}, Type: {dtype}')
print('\n\n')

df.hist(figsize=(8,6))
plt.tight_layout()
plt.suptitle('Histograms of IRIS Dataset Features')
plt.show()