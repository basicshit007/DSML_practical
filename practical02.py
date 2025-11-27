import pandas as pd
df=pd.read_csv('./Telecom Churn.csv')
df=df.select_dtypes(include=['number'])  # Keep only numeric columns

print(df.min())
print('\n\n')
print(df.max())
print('\n\n')
print(df.mean(numeric_only=True))
print('\n\n')
print(df.median(numeric_only=True))
print('\n\n')
range_values=df.max()-df.min()
print(range_values)
print('\n\n')
print(df.std(numeric_only=True))
print('\n\n')
print(df.var(numeric_only=True))
print('\n\n')
percentiles=df.quantile([0.25,0.50,0.75] )
print(percentiles)
print('\n\n')
print(df.dtypes) #data types of each column
print('\n\n')