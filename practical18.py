import pandas as pd

df=pd.read_csv('./House Data.csv')

categorical_cols= df.select_dtypes(include=['object']).columns
numeric_cols=df.select_dtypes(include=['number']).columns

print("Categorical Columns:\n", categorical_cols)
print('\n\n')
print("Numeric Columns:\n", numeric_cols)
print('\n\n')


            
            
for cat in categorical_cols:
    for num in numeric_cols:
        grouped_stats=df.groupby(cat)[num].agg(['min', 'max', 'mean', 'median', 'std', 'var'])
        print(f"========{num} grouped by {cat}========")
        print(grouped_stats)
        print('\n\n')