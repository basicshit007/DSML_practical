import pandas as pd
df=pd.read_csv('./Covid Vaccine Statewise.csv')

print(df.head())
print('\n\n')

print(df.describe(include='all')) #summary statistics for all columns
print('\n\n')

print("\n--- State-wise First Dose Vaccination ---")
first_dose=df.groupby('State')['First Dose Administered'].sum()
print(f"{first_dose}:.2f")
print('\n\n')
print("\n--- State-wise Second Dose Vaccination ---")
second_dose=df.groupby('State')['Second Dose Administered'].sum()
print(second_dose)
print('\n\n')

