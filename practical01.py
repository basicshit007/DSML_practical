import pandas as pd

df=pd.read_csv('./Titanic.csv')

print(df.head())

print(df["Name"].head()) #selecting a single column
print(df[["Name","Age"]].head()) #selecting multiple columns
print(df.iloc[0]) #selecting a single row by index
print(df.iloc[0:5]) #selecting multiple rows by index range
print(df[df["Age"]>30].head()) #filtering rows based on a condition
print('\n\n')
sort_data= df.sort_values(by="Age",ascending=False)
print(sort_data.head())
print('\n\n')
print(df.describe()) #summary statistics
print('\n\n')
print(df.isnull().sum()) #checking for missing values
print('\n\n')
print(df.describe(include='all')) #summary statistics for all columns
print('\n\n')
print(df.dtypes) #data types of each column
print('\n\n')
