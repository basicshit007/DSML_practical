import pandas as pd

df=pd.read_csv('./Covid Vaccine Statewise.csv')

print(df.head())
print('\n\n')

print(df.describe(include='all')) #summary statistics for all columns
print('\n\n')

males_vaccinated=df["Male(Individuals Vaccinated)"].sum()
females_vaccinated=df["Female(Individuals Vaccinated)"].sum()

print(f"Total Males Vaccinated: {males_vaccinated}")
print(f"Total Females Vaccinated: {females_vaccinated}")
print('\n\n')