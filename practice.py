import pandas as pd

df=pd.read_csv('./IRIS.csv')

species_list=df['species'].unique()

for species in species_list:
    
    data=df[df['species']==species]
    data=data.select_dtypes(include=['number'])
    print(f"--- Statistics for {species} ---")

        # Basic statistics
    print("\nMean:\n", data.mean())
    print("\nMedian:\n", data.median())
    print("\nStandard Deviation:\n", data.std())
    print("\nMinimum:\n", data.min())
    print("\nMaximum:\n", data.max())
        # Percentiles
    print("\nPercentiles (25%, 50%, 75%):\n", 
          data.quantile([0.25, 0.50, 0.75]))