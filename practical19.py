import pandas as pd
df=pd.read_csv('./IRIS.csv')

print(df.head())
print('\n\n')

species_list=df['species'].unique()

for species in species_list:
    
    data=df[df['species']==species]
    
    
    print(f"--- Statistics for {species} ---")
     # Basic statistics
    print("\nMean:\n", data.mean(numeric_only=True))
    print("\nMedian:\n", data.median(numeric_only=True))
    print("\nStandard Deviation:\n", data.std(numeric_only=True))
    print("\nMinimum:\n", data.min(numeric_only=True))
    print("\nMaximum:\n", data.max(numeric_only=True))
     # Percentiles
    print("\nPercentiles (25%, 50%, 75%):\n", 
          data.quantile([0.25, 0.50, 0.75], numeric_only=True))